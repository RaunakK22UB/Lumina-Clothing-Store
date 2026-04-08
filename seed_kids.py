import os
import django
import sys

# Ensure django is set up correctly in case we run it standalone without shell
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "clothing.settings")
django.setup()

from backend.models import Product, Category, ProductCategory
import datetime

# Create Category if missing
c, _ = Category.objects.get_or_create(name='K')

images = ['kids_shirt_1_1775666934308.png', 'kids_shirt_2_1775666952358.png', 'kids_shirt_3_1775666970577.png']
names = ["Dino Cartoon T-Shirt", "Space Rocket Hoodie", "Sunshine Summer Shirt"]
prices = [19.99, 34.99, 14.99]

for i, img in enumerate(images):
    p = Product.objects.create(
        product_name=names[i],
        label='NEW',
        subcategory='S',
        price=prices[i],
        pub_date=datetime.date.today(),
        path=f'images/{img}',
        description=f"A beautiful kids clothing item: {names[i]}.",
        material="Cotton 100%"
    )
    ProductCategory.objects.create(product=p, category=c)

print("Kids products added successfully!")
