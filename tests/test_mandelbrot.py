from omnibus.mandelbrot import escape_counts


def test_escape_counts():
    # 열은 x = -2, 0, 2이고 행은 y = -2, 0, 2
    counts = escape_counts((-2, 2), (-2, 2), size=3)
    assert counts[1].tolist() == [0, 0, 2]  # c = 2: 2, 6에서 벗어난다
    assert counts[0, 0] == 1  # |c| > 2면 바로 벗어난다


def test_set_is_symmetric_about_real_axis():
    counts = escape_counts((-2, 0.5), (-1.25, 1.25), size=50)
    assert (counts == counts[::-1]).all()
