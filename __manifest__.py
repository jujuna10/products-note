{
    'name': "Products Notes",

    'description': """
        შენიშვნების მოდული პროდუქტებზე
    """,

    'author': "Niko Zhuzhunadze",
    'version': '18.0.0.1',

    'depends': ['base','stock'],

    'data': [
        'security/groups.xml',
        'data/rules.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/products_note.xml',
        'views/products_form_inherit.xml'
    ],
    'application': True,

}

