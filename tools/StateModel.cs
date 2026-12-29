// Independent C# storage-lifetime model. No hardware, file, driver or device code.
// Two value types use one enclosing class's static reference. A private field
// in each value type serves as the control. Integers label synthetic samples.
using System;

internal partial class Model {
    private static int[] current;
    internal struct A {
        private readonly int[] local;
        internal A(int[] sample) { current = sample; local = sample; }
        internal int Shared { get { return current[0]; } }
        internal int Local { get { return local[0]; } }
    }
}
internal partial class Model {
    internal struct B {
        private readonly int[] local;
        internal B(int[] sample) { current = sample; local = sample; }
        internal int Shared { get { return current[0]; } }
        internal int Local { get { return local[0]; } }
    }
    private static int Main() {
        Console.WriteLine("order,first_before,second,first_after_shared,first_after_local");
        foreach(string order in new string[] {"AA","AB","BA","BB"}) {
            A a = default(A); B b = default(B);
            if(order[0]=='A') a=new A(new int[]{11}); else b=new B(new int[]{11});
            int before=order[0]=='A'?a.Shared:b.Shared;
            int second=order[1]=='A'?new A(new int[]{22}).Shared:new B(new int[]{22}).Shared;
            int after=order[0]=='A'?a.Shared:b.Shared;
            int control=order[0]=='A'?a.Local:b.Local;
            Console.WriteLine("{0},{1},{2},{3},{4}",order,before,second,after,control);
            if(before!=11 || second!=22 || after!=22 || control!=11) return 1;
        }
        return 0;
    }
}
