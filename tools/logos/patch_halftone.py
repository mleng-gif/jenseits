import sys
p = sys.argv[1]; s = open(p).read()
if 'fieldm' not in s:
    a = '"field":{"editor":"text","default":""},'
    assert s.count(a) == 1; s = s.replace(a, a + '"fieldm":{"editor":"text","default":""},')
    a = "prev.field !== this.props.field)"
    assert s.count(a) == 1; s = s.replace(a, "prev.field !== this.props.field || prev.fieldm !== this.props.fieldm)")
    a = "const src = this.props.field || '/_blob/40cd087330a76e390cdae2fc401c3bd4';"
    assert s.count(a) == 1
    s = s.replace(a, "const src = (this.props.fieldm && this.w < 2880 * this.s * 0.8) ? this.props.fieldm : (this.props.field || '/_blob/40cd087330a76e390cdae2fc401c3bd4');")
    open(p, 'w').write(s)
