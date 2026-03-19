from os import environ
import random
SESSION_CONFIGS = [
     dict(
         name='consensus_counterfactual',
         app_sequence=['consent', 'demographics', 'instructions', 'nickname', 'prerating', 'instructions2', 'multiplayer_app', 'instructionspost', 'postrating', 'survey_narcissism', 'survey_socialanxiety', 'thanks'],
         #app_sequence=['prerating', 'instructions','nickname', 'multiplayer_app', 'postrating', 'survey_narcissism', 'survey_socialanxiety', 'thanks'],


         num_demo_participants=3
     ),
]


# prolific
SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=0.00, participation_fee=7.50, doc=""
)

# mTurk
"""SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=0.00, participation_fee=10.00, doc=""

) """

PARTICIPANT_FIELDS = ['name']
SESSION_FIELDS = []

# ISO-639 code
# for example: de, fr, ja, ko, zh-hans
LANGUAGE_CODE = 'en'

# e.g. EUR, GBP, CNY, JPY
REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')
OTREE_PRODUCTION=1
DEMO_PAGE_INTRO_HTML = """ """

SECRET_KEY = '8142853762752'
