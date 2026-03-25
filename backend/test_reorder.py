import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ai_engine.ml.reorder import get_reorder_recommendations

result = get_reorder_recommendations()
print('Reorder recommendations:')
for r in result:
    print(f'{r["product"]}: {r["status"]} (reorder: {r["recommended_reorder"]})')