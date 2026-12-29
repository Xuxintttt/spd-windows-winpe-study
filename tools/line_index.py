"""Rebuild a structural index from a clean local checkout. No upstream code is run."""
from pathlib import Path
from collections import Counter
import hashlib
import csv
import re
import sys

from tree_sitter import Language, Parser
import tree_sitter_c_sharp
import tree_sitter_cpp

BASE = Path(__file__).resolve().parents[1]
REV = "cf9bc8ee08962096db8c5727c0f0d339ccabc662"
LINK = "https://github.com/1a2m3/SPD-Reader-Writer/blob/" + REV + "/"
PARSERS = {
    ".cs": Parser(Language(tree_sitter_c_sharp.language())),
    ".ino": Parser(Language(tree_sitter_cpp.language())),
}
SCOPE = {'namespace_declaration','class_declaration','struct_declaration','interface_declaration',
         'method_declaration','constructor_declaration','property_declaration','enum_declaration',
         'function_definition','class_specifier','struct_specifier','enum_specifier','record_declaration'}
ROLE = {
    'using_directive':'引入命名空间', 'namespace_declaration':'组织命名空间',
    'documentation_comment':'说明契约或字段含义', 'comment':'注释，不独立执行',
    'class_declaration':'声明类', 'struct_declaration':'声明值类型', 'interface_declaration':'约定接口',
    'method_declaration':'定义方法签名', 'parameter':'声明一个形参', 'constructor_declaration':'声明构造函数',
    'property_declaration':'声明属性', 'field_declaration':'声明成员字段', 'accessor_declaration':'定义属性访问器',
    'enum_declaration':'组织枚举类型', 'enum_member_declaration':'声明枚举成员', 'arrow_expression_clause':'表达式体',
    'attribute_list':'声明元数据特性', 'global_attribute':'声明程序集特性',
    'local_declaration_statement':'声明局部变量', 'variable_declarator':'绑定名称与初值',
    'for_statement':'计数循环及边界', 'foreach_statement':'逐项遍历', 'for_range_loop':'逐项遍历',
    'while_statement':'条件循环判断','do_statement':'至少执行一次的循环',
    'return_statement':'返回调用方', 'if_statement':'依据条件分支','else_clause':'进入备选分支',
    'continue_statement':'转到下一轮', 'break_statement':'离开当前循环或选择结构',
    'throw_statement':'以异常中止当前路径','try_statement':'开始受保护的语句块','catch_clause':'处理异常',
    'finally_clause':'完成收尾工作','using_statement':'约束资源生命期','lock_statement':'同步共享状态',
    'invocation_expression':'调用方法','argument':'提供实参或表达式','call_expression':'调用函数',
    'assignment_expression':'赋值或更新局部状态', 'expression_statement':'计算表达式或调用',
    'switch_statement':'根据取值分派','switch_section':'选择分支','case_statement':'选择分支',
    'initializer_expression':'构造初始内容','initializer_list':'构造初始内容',
    'function_definition':'定义固件函数','declaration':'声明变量或函数','preproc_include':'包含头文件',
    'preproc_def':'预处理定义','preproc_if':'编译条件','preproc_ifdef':'编译条件',
    'binary_expression':'组合两个操作数','conditional_expression':'按条件选择一个值',
    'object_creation_expression':'构造对象','array_creation_expression':'分配数组','delegate_declaration':'声明委托',
    'preproc_region':'源码分区起点','preproc_endregion':'源码分区终点',
    'switch_expression':'按模式选择值','switch_expression_arm':'模式匹配项','cast_expression':'显式类型转换',
    'element_access_expression':'读取下标处的值','member_access_expression':'访问对象成员',
    'compound_statement':'复合语句','block':'语句块','declaration_list':'类型成员列表',
}
def scope_name(node, raw):
    name = node.child_by_field_name('name')
    if name is None and node.type == 'function_definition':
        name = node.child_by_field_name('declarator')
        if name:
            name = name.child_by_field_name('declarator') or name
    if name:
        label = raw[name.start_byte:name.end_byte].decode('utf-8')
        if re.fullmatch(r'[a-zA-Z_][a-zA-Z_0-9.]{0,72}',label):
            return label
    return ''

def structural(raw, ext, path):
    # One row per original physical line, including comments, blanks and delimiters.
    # The configuration header has only comments and macros; index lexically.
    lines=raw.splitlines()
    tree = PARSERS[ext].parse(raw) if ext in PARSERS else None
    if tree and tree.root_node.has_error:
        raise ValueError("Unexpected syntax tree recovery in "+path)
    start = 0
    for number, line in enumerate(raw.splitlines(keepends=True),1):
        clean=lines[number-1].strip()
        pos=start+len(line)-len(line.lstrip())
        start+=len(line)
        scope=[]; role=""; node_type=""; chain=[]
        if tree and clean:
            n=tree.root_node.named_descendant_for_byte_range(pos,pos+1)
            while n:
                chain.append(n)
                if n.type in SCOPE:
                    q=scope_name(n,raw)
                    if q:scope.append(q)
                n=n.parent
        if not clean:
            node_type,role='blank','空行'
        elif ext=='.cmd':
            node_type='batch'
            role=['清理旧库文件','清理旧程序文件','声明核心库构建目标','声明命令行构建目标'][number-1]
        elif ext=='.h':
            node_type,role=('preproc_def','固件配置宏') if clean.startswith(b'#') else ('comment','说明配置项或来源')
        elif any(n.type.endswith('comment') for n in chain):
            node_type=next(n.type for n in chain if n.type.endswith('comment'))
            role=ROLE.get(node_type,'注释')
        elif re.fullmatch(rb'[{}()\[\];,]+\s*(?://.*)?',clean):
            node_type='delimiter';role='结束结构或参数列表' if clean[:1] in b'}])' else '作用域或定界符'
        elif clean.startswith(b'else'):
            node_type='else';role='进入备选分支'
        elif '/Resources.cs' in path and re.match(rb'(0x[0-9a-fA-F]+|[0-9]+),',clean):
            node_type='literal-data';role='资源常量列表的延续'
        else:
            # Prefer the broadest named construct starting on this line at its first token.
            starters=[n for n in reversed(chain) if n.start_byte==pos and n.type in ROLE and n.type not in ('block','compound_statement','declaration_list','expression_statement')]
            active=starters or [n for n in chain if n.type in ROLE]
            node_type=active[0].type if active else (chain[0].type if chain else 'other')
            role=ROLE.get(node_type,'声明或表达式的一部分')
            if not starters and active and active[0].start_point[0]+1<number:role+='（续）'
        yield [number, '.'.join(reversed(scope[:3])) or '—', node_type, role]

def run(root, out):
    out.mkdir(exist_ok=True, parents=True)
    rows=list(csv.DictReader((BASE/'data'/'source.csv').read_text(encoding='utf-8').splitlines()))
    summary=Counter(); total=0
    toc=['# 源码逐行结构索引','',
         '索引逐行记录所属声明、主语法角色和中文解释。选段的语义审读见[主机层](../analysis/architecture.md)、[比较与返回值](../analysis/comparison.md)和[字段与校验](../analysis/structure.md)。','',
         'C# 和固件主文件由 Tree-sitter 分析，以每行首个非空字符所在结构分类。一行有多个操作时只给一个主类。头文件按注释、宏划分，构建脚本按四行的作用标记。注释、空白与资源常量占用的行也计入。所属声明截取最内三层，不给空白行强行归属。结构标签用来定位原文，不能当作运行记录或人工审读结论。','',
         '| 上游原文 | 物理行 | 逐行注释 |','|---|---:|---|']
    for row in rows:
        name=row['path']; path=root/name; raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=row['sha256']:
            raise ValueError("Source differs from recorded bytes: "+name)
        target=out/(path.name+'.tsv')
        result=list(structural(raw,path.suffix,name))
        if len(result)!=int(row['n_lines']):raise ValueError(name)
        with target.open('w',encoding='utf-8',newline='') as stream:
            writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
            writer.writerow(['源行','所在声明','语法标记','阅读提示'])
            writer.writerows(result)
        toc.append(f'| [{name}]({LINK}{name}) | {len(result)} | [TSV]({target.name}) |')
        summary.update(r[2] for r in result)
        total+=len(result)
    toc+=['',f'合计 {len(rows)} 个文件，{total:,} 个物理行。含 {summary["blank"]:,} 个空白行。','']
    (out/'README.md').write_text('\n'.join(toc),encoding='utf-8',newline='\n')
    print('Structural index:',len(rows),'files,',total,'lines. Top labels:',summary.most_common(8))
if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit("python line_index.py SOURCE_ROOT EMPTY_OUTPUT_DIR")
    run(Path(sys.argv[1]),Path(sys.argv[2]))
