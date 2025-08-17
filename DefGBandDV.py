
gb=2
def func1():
    global gb
    gb=gb+1
    print(gb)
def func2(n=1):
    global gb
    gb=gb+2
    print(gb+n)
func1()
func2()
func1()
func2()
