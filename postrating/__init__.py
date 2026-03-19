from otree.api import *
from os import environ
import random
import time


doc = """
Post-Rating
"""


class C(BaseConstants):
    NAME_IN_URL = 'postrating'
    PLAYERS_PER_GROUP = 3
    NUM_ROUNDS = 6

    colors = ["red", "blue", "green", "Gold", "purple", "DarkOrange"]
    images = ["images/circle.png", "images/square.png", "images/triangle.png", "images/hexagon.png", "images/transparent.png"]
    random.shuffle(colors)
    print(colors)


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    choice = models.IntegerField(
        label="How pleasant do you find this image?",
        widget=widgets.RadioSelectHorizontal,
        choices=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        initial=5
    )
    color = models.StringField()

    rating_phase_start_time = models.FloatField(blank=True)
    stimulus_onset_time = models.FloatField(blank=True)
    response_time = models.FloatField(blank=True)
    reaction_time = models.FloatField(blank=True)
    fixation_start_time = models.FloatField(blank=True)

# PAGES

class Fixation(Page):
    form_model = 'player'
    timeout_seconds = 1
    def before_next_page(player: Player, timeout_happened):
        current_time = time.time()
        experiment_start = player.participant.vars.get('postrating_start_time', current_time)
        player.fixation_start_time = current_time - experiment_start



class RatingChoicePost(Page):
    form_model = 'player'
    form_fields = ['choice']
    def live_method(player, data):
        if 'timing_data' in data:
            player.stimulus_onset_time = float(data['timing_data']['stimulus_onset'])
            player.response_time = float(data['timing_data']['response_time'])
            player.reaction_time = float(data['timing_data']['reaction_time'])
            print(f"Post-rating timing: {data['timing_data']}")
        return {}
    @staticmethod
    def vars_for_template(player: Player):
        player.color = C.colors[player.round_number-1]
        color = player.color
        return dict(
            image = C.images[4],
            color = C.colors[player.round_number-1],
            trial_number = player.round_number,
            total_trials = C.NUM_ROUNDS
        )
    def before_next_page(player: Player, timeout_happened):
        if player.round_number == 1:
            start_time = time.time()
            player.participant.vars['postrating_start_time'] = start_time
        player.rating_phase_start_time = player.participant.vars.get('postrating_start_time')


class RatingChoicePostWaitPage(WaitPage):
    pass


class Results(Page):
    pass


page_sequence = [RatingChoicePost, Fixation]
def custom_export(players):
    yield ['participantSessionId', 'participantNum', 'postratingChoice', 'color',
           'rating_phase_start_time', 'stimulus_onset_time', 'response_time',
           'reaction_time', 'fixation_start_time']

    for p in players:
        participant = p.participant
        session = p.session
        yield [participant.id_in_session, participant.code, p.choice, p.color,
               p.rating_phase_start_time, p.stimulus_onset_time, p.response_time,
               p.reaction_time, p.fixation_start_time]