from bond import bond_price


def test_price_equals_face_when_ytm_equals_coupon():
    """票面利率 = 到期收益率时，价格应等于面值。"""
    assert abs(bond_price(ytm=0.03) - 100) < 1e-9


def test_price_falls_when_ytm_rises():
    """收益率上升，价格下跌（利率风险）。"""
    assert bond_price(ytm=0.05) < bond_price(ytm=0.03)


def test_price_rises_when_ytm_falls():
    """收益率下降，价格上涨。"""
    assert bond_price(ytm=0.01) > bond_price(ytm=0.03)