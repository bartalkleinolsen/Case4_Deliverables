"""Independent executed-code answers. These are not model responses."""
from decimal import Decimal,ROUND_FLOOR,ROUND_HALF_UP
from pathlib import Path
import json
D=Decimal
bought=1247
sold=int((D(bought)*D('0.83')).to_integral_value(rounding=ROUND_FLOOR))
returned=int((D(sold)*D('0.07')).to_integral_value(rounding=ROUND_FLOOR))
unsold=bought-sold
price=D('64.90')*(1-D('0.12'))
sales=D(sold)*price
refunds=D(returned)*price
clearance=D(unsold)*D('21.40')
purchase=D(bought)*D('38.75');shipping=D(bought)*D('2.85');fixed=D('6730')
profit=sales-refunds+clearance-purchase-shipping-fixed
result={'provenance':'Independent Python execution; not a model response','interpretation':'Unsold means units never sold initially; returned units have no resale proceeds. Refunds use the discounted actual selling price.','bought':bought,'sold':sold,'returned':returned,'unsold':unsold,'discounted_unit_price':str(price),'sales':str(sales),'refunds':str(refunds),'clearance_proceeds':str(clearance),'purchase_cost':str(purchase),'shipping_cost':str(shipping),'fixed_cost':str(fixed),'profit_unrounded':str(profit),'final_profit':str(profit.quantize(D('0.01'),rounding=ROUND_HALF_UP)),'decimal_larger':'9.9' if D('9.9')>D('9.11') else '9.11','strawberry_r_count':'strawberry'.count('r'),'every_third_character':'Ubiquitous'[::3],'one_based_character_positions':list(range(1,len('Ubiquitous')+1,3))}
# Separate integer-currency check: all amounts in thousandths of one euro.
profit_milli=(sold-returned)*57112+unsold*21400-bought*38750-bought*2850-6730000
assert D(profit_milli)/1000==profit
out=Path(__file__).with_name('independent_answers.json');out.write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
