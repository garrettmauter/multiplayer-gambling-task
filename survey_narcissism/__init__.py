from otree.api import *
import random


doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'survey_narcissism'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1




class Subsession(BaseSubsession):
    pass

class Group(BaseGroup):
    pass




class Player(BasePlayer):

    q1 = models.IntegerField(
        label="1: I find it easy to manipulate people.<br> 0: I don't like it when I find myself manipulating people.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q2 = models.IntegerField(
        label="0: When people compliment me I get embarrassed.<br> 1: I know that I am a good person because everybody keeps telling me so. ",
        widget=widgets.RadioSelect,
        choices=[0, 1]
    )
    q3 = models.IntegerField(
        label="1: I like having authority over other people.<br> 0: I don't mind following orders.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q4 = models.IntegerField(
        label="1: I insist upon getting the respect that is due me.<br> 0: I usually get the respect I deserve. ",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q5 = models.IntegerField(
        label="0: I don't particularly like to show off my body.<br> 1: I like to show off my body.",
        widget=widgets.RadioSelect,
        choices=[0, 1]
    )
    q6 = models.IntegerField(
        label="1: I have a strong will to power.<br> 0: Power for its own sake doesn't interest me.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q7 = models.IntegerField(
        label="1: I expect a great deal from other people.<br> 0: I like to do things for other people.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q8 = models.IntegerField(
        label="0: My body is nothing special.<br> 1: I like to look at my body.",
        widget=widgets.RadioSelect,
        choices=[0, 1]
    )
    q9 = models.IntegerField(
        label="0: Being in authority doesn't mean much to me.<br> 1: People always seem to recognize my authority.",
        widget=widgets.RadioSelect,
        choices=[0, 1]
    )
    q10 = models.IntegerField(
        label="1: I will never be satisfied until I get all that I deserve.<br> 0: I will take my satisfactions as they come.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q11 = models.IntegerField(
        label="0: I try not to be a show off.<br> 1: I will usually show off if I get the chance.",
        widget=widgets.RadioSelect,
        choices=[0, 1]
    )
    q12 = models.IntegerField(
        label="1: I am a born leader.<br> 0: Leadership is a quality that takes a long time to develop.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )
    q13 = models.IntegerField(
        label="1: I like to look at myself in the mirror.<br> 0: I am not particularly interested in looking at myself in the mirror.",
        widget=widgets.RadioSelect,
        choices=[1, 0]
    )

# PAGES
class Questions(Page):
    form_model = 'player'
    form_fields = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 'q9', 'q10', 'q11', 'q12', 'q13']







page_sequence = [Questions]


def custom_export(players):
    #header row
    yield ['participantSessionId', 'participantNum', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 'q9', 'q10', 'q11', 'q12', 'q13']


    #now, data rows:
    for p in players:
        participant = p.participant
        #player = p.player
        session = p.session
        subsession = p.subsession
        group = p.group
        #put all variable names in the following list, including class, for ex: participant.choice, session.cellColors, group.rewardLeft
        yield [participant.id_in_session, participant.code, p.q1, p.q2, p.q3, p.q4, p.q5, p.q6, p.q7, p.q8, p.q9, p.q10, p.q11, p.q12, p.q13]