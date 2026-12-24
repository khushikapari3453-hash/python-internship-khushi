
def calculate_ctr(clicks, impressions):
    if impressions > 0:
        return (clicks / impressions) * 100
    return 0


def calculate_cpc(spend, clicks):
    if clicks > 0:
        return spend / clicks
    return None
