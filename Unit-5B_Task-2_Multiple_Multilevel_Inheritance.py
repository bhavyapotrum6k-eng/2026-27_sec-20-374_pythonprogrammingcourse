class A:
    def show_a(self):
        print("A")

class B:
    def show_b(self):
        print("B")

class C(A, B):
    def show_c(self):
        print("C")

class D(C):
    def show_d(self):
        print("D")

d = D()
d.show_a()
d.show_b()
d.show_c()
d.show_d()