def pv(cashflows, ytm):
    """把一串 (期数, 现金流) 按年化收益率折现求和。"""
    return sum(cf / (1 + ytm) ** t for t, cf in cashflows)


def bond_price(face=100, coupon_rate=0.03, years=3, ytm=0.03):
    """固定利率债券定价：每年付息一次，到期还本。"""
    cfs = [(t, face * coupon_rate) for t in range(1, years + 1)]
    cfs.append((years, face * coupon_rate + face))
    return pv(cfs, ytm)

# 加了一行注释，练习提交流程