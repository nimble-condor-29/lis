import bisect, glob;
c, = glob.glob("/input/*");
b = open(f'/output/{c[7:-3]}.out', 'w');
c = map(int, open(c).read().split());
for n in range(next(c)):
    r = list()
    for n in range(next(c)):s = bisect.bisect_left(r, y:=next(c));r[s:s + 1]=y,
    print(len(r), file=b)