"""
Pre-populated CraveRoyale food catalog.
Provides instant, delicious choices across all course categories
with icons, tags, and descriptions.
"""

DEFAULT_CATEGORIES = [
    {
        'id': 'appetizer',
        'name': 'Appetizers & Starters',
        'emoji': '🍟',
        'subtitle': 'Warm up your appetite with something crispy or savory!',
        'default_selected': True,
    },
    {
        'id': 'main',
        'name': 'Main Course',
        'emoji': '🍔',
        'subtitle': 'The heavy hitter of tonight\'s dinner table!',
        'default_selected': True,
    },
    {
        'id': 'drink',
        'name': 'Drinks & Beverages',
        'emoji': '🥤',
        'subtitle': 'Something cold, bubbly, or sweet to sip on!',
        'default_selected': True,
    },
    {
        'id': 'dessert',
        'name': 'Dessert & Sweets',
        'emoji': '🍰',
        'subtitle': 'Finish off the feast on a high note!',
        'default_selected': True,
    },
    {
        'id': 'latenight',
        'name': 'Midnight Snack',
        'emoji': '🌙',
        'subtitle': 'Extra bite for late-night cravings or movie munching!',
        'default_selected': False,
    },
]

FOOD_CATALOG = [
    # Appetizers
    {
        'id': 'app-1',
        'name': 'Loaded French Fries',
        'category': 'appetizer',
        'emoji': '🍟',
        'tag': 'Crispy',
        'desc': 'Golden fries smothered in melted cheese, bacon bits, and scallions.'
    },
    {
        'id': 'app-2',
        'name': 'Buffalo Chicken Wings',
        'category': 'appetizer',
        'emoji': '🍗',
        'tag': 'Spicy',
        'desc': 'Crispy tossed in tangy buffalo glaze with ranch dip.'
    },
    {
        'id': 'app-3',
        'name': 'Cheesy Nachos Supreme',
        'category': 'appetizer',
        'emoji': '🫕',
        'tag': 'Cheesy',
        'desc': 'Tortilla chips with jalapeños, queso, salsa, and guacamole.'
    },
    {
        'id': 'app-4',
        'name': 'Crispy Calamari',
        'category': 'appetizer',
        'emoji': '🦑',
        'tag': 'Seafood',
        'desc': 'Tender fried squid rings served with garlic lemon aioli.'
    },
    {
        'id': 'app-5',
        'name': 'Steamed / Pan-Fried Dumplings',
        'category': 'appetizer',
        'emoji': '🥟',
        'tag': 'Asian',
        'desc': 'Juicy pork and chive dumplings with chili soy sauce.'
    },
    {
        'id': 'app-6',
        'name': 'Garlic Cheese Bread',
        'category': 'appetizer',
        'emoji': '🥖',
        'tag': 'Comfort',
        'desc': 'Warm toasted baguette with roasted garlic and melted mozzarella.'
    },
    {
        'id': 'app-7',
        'name': 'Crispy Spring Rolls',
        'category': 'appetizer',
        'emoji': '🌯',
        'tag': 'Crunchy',
        'desc': 'Golden vegetable spring rolls with sweet chili dipping sauce.'
    },
    {
        'id': 'app-8',
        'name': 'Mozzarella Sticks',
        'category': 'appetizer',
        'emoji': '🧀',
        'tag': 'Cheesy',
        'desc': 'Crispy breaded mozzarella with an epic cheese pull and marinara.'
    },
    {
        'id': 'app-9',
        'name': 'Golden Onion Rings',
        'category': 'appetizer',
        'emoji': '🧅',
        'tag': 'Crispy',
        'desc': 'Beer-battered jumbo onion rings with smoked campfire sauce.'
    },
    {
        'id': 'app-10',
        'name': 'Spicy Edamame',
        'category': 'appetizer',
        'emoji': '🫛',
        'tag': 'Healthy',
        'desc': 'Steamed soybean pods tossed in sea salt, sesame, and chili oil.'
    },

    # Main Course
    {
        'id': 'main-1',
        'name': 'Double Smash Cheeseburger',
        'category': 'main',
        'emoji': '🍔',
        'tag': 'Juicy',
        'desc': 'Two crispy-edged beef patties, American cheese, secret sauce, pickles.'
    },
    {
        'id': 'main-2',
        'name': 'Pepperoni Pizza',
        'category': 'main',
        'emoji': '🍕',
        'tag': 'Classic',
        'desc': 'Wood-fired crust with bubbling mozzarella, rich sauce, and crisp pepperoni.'
    },
    {
        'id': 'main-3',
        'name': 'Tonkotsu Ramen',
        'category': 'main',
        'emoji': '🍜',
        'tag': 'Comfort',
        'desc': 'Rich creamy pork bone broth with chashu pork, ramen egg, and spring onions.'
    },
    {
        'id': 'main-4',
        'name': 'Crispy Fried Chicken',
        'category': 'main',
        'emoji': '🍗',
        'tag': 'Crunchy',
        'desc': 'Extra crunchy buttermilk chicken thighs with hot honey and biscuits.'
    },
    {
        'id': 'main-5',
        'name': 'Street Tacos Trio',
        'category': 'main',
        'emoji': '🌮',
        'tag': 'Mexican',
        'desc': 'Carne asada and al pastor tacos topped with cilantro, onions, and salsa verde.'
    },
    {
        'id': 'main-6',
        'name': 'Ribeye Steak & Fries',
        'category': 'main',
        'emoji': '🥩',
        'tag': 'Gourmet',
        'desc': 'Pan-seared garlic herb ribeye with golden shoestring french fries.'
    },
    {
        'id': 'main-7',
        'name': 'Spaghetti Carbonara',
        'category': 'main',
        'emoji': '🍝',
        'tag': 'Italian',
        'desc': 'Al dente spaghetti tossed with guanciale, pecorino cheese, and black pepper.'
    },
    {
        'id': 'main-8',
        'name': 'Sushi & Nigiri Platter',
        'category': 'main',
        'emoji': '🍣',
        'tag': 'Japanese',
        'desc': 'Fresh salmon, tuna, spicy crab rolls, and avocado with wasabi and ginger.'
    },
    {
        'id': 'main-9',
        'name': 'Chicken Biryani',
        'category': 'main',
        'emoji': '🍛',
        'tag': 'Spiced',
        'desc': 'Fragrant basmati rice layered with spiced marinated chicken and raita.'
    },
    {
        'id': 'main-10',
        'name': 'Smoked BBQ Pork Ribs',
        'category': 'main',
        'emoji': '🍖',
        'tag': 'Smoky',
        'desc': 'Fall-off-the-bone tender baby back ribs basted in brown sugar BBQ glaze.'
    },
    {
        'id': 'main-11',
        'name': 'California Burrito',
        'category': 'main',
        'emoji': '🌯',
        'tag': 'Loaded',
        'desc': 'Steak, French fries, melted cheese, sour cream, and guacamole in a warm tortilla.'
    },
    {
        'id': 'main-12',
        'name': 'Fish & Chips',
        'category': 'main',
        'emoji': '🐟',
        'tag': 'British',
        'desc': 'Crispy golden battered cod fillets served with tartar sauce and malt vinegar.'
    },

    # Drinks & Beverages
    {
        'id': 'drink-1',
        'name': 'Brown Sugar Boba Milk',
        'category': 'drink',
        'emoji': '🧋',
        'tag': 'Sweet',
        'desc': 'Fresh milk with slow-cooked brown sugar syrup and chewy tapioca pearls.'
    },
    {
        'id': 'drink-2',
        'name': 'Iced Caramel Macchiato',
        'category': 'drink',
        'emoji': '☕',
        'tag': 'Coffee',
        'desc': 'Chilled espresso over whole milk with vanilla and buttery caramel drizzle.'
    },
    {
        'id': 'drink-3',
        'name': 'Fresh Strawberry Lemonade',
        'category': 'drink',
        'emoji': '🍹',
        'tag': 'Refreshing',
        'desc': 'Tart freshly squeezed lemons blended with ripe sweet strawberries and ice.'
    },
    {
        'id': 'drink-4',
        'name': 'Mango Peach Smoothie',
        'category': 'drink',
        'emoji': '🧃',
        'tag': 'Fruity',
        'desc': 'Tropical blend of sun-ripened mangoes, peaches, and Greek yogurt.'
    },
    {
        'id': 'drink-5',
        'name': 'Craft Beer / IPA',
        'category': 'drink',
        'emoji': '🍺',
        'tag': 'Brews',
        'desc': 'Cold pint of hoppy IPA with bright citrus and floral aroma.'
    },
    {
        'id': 'drink-6',
        'name': 'Vanilla Cola Float',
        'category': 'drink',
        'emoji': '🥤',
        'tag': 'Classic',
        'desc': 'Fizzy Coca-Cola topped with a generous scoop of vanilla bean ice cream.'
    },
    {
        'id': 'drink-7',
        'name': 'Iced Matcha Green Tea Latte',
        'category': 'drink',
        'emoji': '🍵',
        'tag': 'Zen',
        'desc': 'Ceremonial Japanese matcha whisked with creamy oat milk over ice.'
    },
    {
        'id': 'drink-8',
        'name': 'Classic Strawberry Milkshake',
        'category': 'drink',
        'emoji': '🥛',
        'tag': 'Creamy',
        'desc': 'Thick hand-spun shake topped with whipped cream and a maraschino cherry.'
    },

    # Dessert & Sweets
    {
        'id': 'des-1',
        'name': 'Molten Chocolate Lava Cake',
        'category': 'dessert',
        'emoji': '🍫',
        'tag': 'Decadent',
        'desc': 'Warm chocolate cake with a gooey flowing center and vanilla ice cream.'
    },
    {
        'id': 'des-2',
        'name': 'Belgian Waffles & Ice Cream',
        'category': 'dessert',
        'emoji': '🧇',
        'tag': 'Warm',
        'desc': 'Crisp pearl sugar waffle topped with berries, maple syrup, and whipped cream.'
    },
    {
        'id': 'des-3',
        'name': 'Cinnamon Sugar Churros',
        'category': 'dessert',
        'emoji': '🥨',
        'tag': 'Crispy',
        'desc': 'Deep-fried golden pastry sticks with warm spiced Mexican dipping chocolate.'
    },
    {
        'id': 'des-4',
        'name': 'New York Strawberry Cheesecake',
        'category': 'dessert',
        'emoji': '🍰',
        'tag': 'Creamy',
        'desc': 'Dense, silky smooth cream cheese on a graham cracker crust with strawberry glaze.'
    },
    {
        'id': 'des-5',
        'name': 'Glazed Donuts Box',
        'category': 'dessert',
        'emoji': '🍩',
        'tag': 'Sweet',
        'desc': 'Freshly fried yeast donuts coated in a light, shiny sugar glaze.'
    },
    {
        'id': 'des-6',
        'name': 'Classic Italian Tiramisu',
        'category': 'dessert',
        'emoji': '🍮',
        'tag': 'Rich',
        'desc': 'Coffee-soaked ladyfingers layered with whipped mascarpone and cocoa powder.'
    },
    {
        'id': 'des-7',
        'name': 'Fudge Brownie Sundae',
        'category': 'dessert',
        'emoji': '🍨',
        'tag': 'Loaded',
        'desc': 'Warm chewy dark chocolate brownie with vanilla scoops, hot fudge, and sprinkles.'
    },
    {
        'id': 'des-8',
        'name': 'Warm Apple Pie à la Mode',
        'category': 'dessert',
        'emoji': '🥧',
        'tag': 'Homestyle',
        'desc': 'Flaky butter crust packed with spiced cinnamon apples and vanilla bean gelato.'
    },

    # Late Night
    {
        'id': 'late-1',
        'name': 'Late-Night Ramen Cup',
        'category': 'latenight',
        'emoji': '🍜',
        'tag': 'Quick',
        'desc': 'Steaming hot instant noodles with egg and chili paste.'
    },
    {
        'id': 'late-2',
        'name': 'Midnight Drive-Thru Nuggets',
        'category': 'latenight',
        'emoji': '🍗',
        'tag': 'FastFood',
        'desc': 'Crispy 10-piece chicken nuggets with sweet & sour dip.'
    },
    {
        'id': 'late-3',
        'name': 'Buttery Movie Popcorn',
        'category': 'latenight',
        'emoji': '🍿',
        'tag': 'Salty',
        'desc': 'Giant bowl of piping hot popcorn drenched in movie theater butter.'
    },
    {
        'id': 'late-4',
        'name': 'Toasted Cheese Quesadilla',
        'category': 'latenight',
        'emoji': '🧀',
        'tag': 'Cheesy',
        'desc': 'Crispy pan-fried flour tortilla bursting with sharp cheddar and jack cheese.'
    },
]
