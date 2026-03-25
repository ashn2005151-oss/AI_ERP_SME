def stock_decision(stock_quantity, reorder_level=10):
    if stock_quantity <= 0:
        return "OUT OF STOCK – STOP SALES"
    elif stock_quantity <= reorder_level:
        return "LOW STOCK – RESTOCK SOON"
    else:
        return "STOCK OK"
def should_alert(stock, threshold=5):
     return stock <= threshold
