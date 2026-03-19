from otree.api import *


doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'survey_socialanxiety'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass



class Player(BasePlayer):
    q1 = models.IntegerField(
        label="I think about myself as an ineffectual, socially unattractive person.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q2 = models.IntegerField(
        label="I think I'm not interesting enough to be liked by others.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q3 = models.IntegerField(
        label="During social situations, I keep thinking about how I look and try to picture how I appear to others.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q4 = models.IntegerField(
        label="During social interactions, it is often hard for me to stop thinking about what I have just said and how it sounds to others.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q5 = models.IntegerField(
        label="In social situations, I avoid eye contact.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q6 = models.IntegerField(
        label="I try not to attract attention for fear of being negatively evaluated by other people.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q7 = models.IntegerField(
        label="In social situations, I am bothered by various unpleasant feelings and experiences, such as feeling hot, sweating, nervous trembling, palpitations, or difficulty concentrating.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q8 = models.IntegerField(
        label="The anxiety which I feel in social situations significantly disrupts my occupational or academic functioning, or social activities or relationships.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q9 = models.IntegerField(
        label="Before meeting people I don't know well, I'm worried about what they can think of me and how I will be evaluated.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )
    q10 = models.IntegerField(
        label="I deliberate over social interactions long after they end, and think how I acted and whether I was evaluated negatively by others.",
        widget=widgets.RadioSelectHorizontal,
        choices=[
            [1, 'Strongly disagree'],
            [2, 'Disagree'],
            [3, 'Neutral'],
            [4, 'Agree'],
            [5, 'Strongly Agree'],
        ]
    )


# PAGES
class Questions(Page):
    form_model = "player"
    form_fields = ["q1", "q2", "q3", "q4", "q5", "q6", "q7", "q8", "q9", "q10"]


class ResultsWaitPage(WaitPage):
    pass


class Results(Page):
    pass


page_sequence = [Questions]


def custom_export(players):
    #header row
    yield ['participantSessionId', 'participantNum', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8', 'q9', 'q10']


    #now, data rows:
    for p in players:
        participant = p.participant
        #player = p.player
        session = p.session
        subsession = p.subsession
        group = p.group
        #put all variable names in the following list, including class, for ex: participant.choice, session.cellColors, group.rewardLeft
        yield [participant.id_in_session, participant.code, p.q1, p.q2, p.q3, p.q4, p.q5, p.q6, p.q7, p.q8,
        p.q9, p.q10]