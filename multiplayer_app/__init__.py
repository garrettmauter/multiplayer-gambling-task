from otree.api import *
import random
import time


doc = """
Multiplayer Gambling
"""



class C(BaseConstants):
    NAME_IN_URL = 'multiplayer_app'
    PLAYERS_PER_GROUP = 3
    NUM_ROUNDS = 150
    payoffFullCons = 2
    payoffHalfCons = 1
    payoffDiss = 0
    cellColors = ["red", "blue", "green", "Gold"]
    cellColorsPartial = ["purple", "DarkOrange"]
    images = ["diamond", "square", "triangle", "circle", "gear", "teardrop"]
    rewardLevel = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    # 60 high trials, (24 each for shape 1 and 2, 12 for shape 3 (will only appear in 20% of trials))
    randomDrawHigh = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2]
    # 60 low trials, (24 each for shape 1 and 2, 12 for shape 3 (will only appear in 20% of trials))
    randomDrawLow = [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,
    3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,
    3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5]
    randomDrawHigh0 = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]
    randomDrawHigh1 = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]
    randomDrawHigh2 = [0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,
    0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,
    0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1]
    randomDrawLow3 = [4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,
    4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5]
    randomDrawLow4 = [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,
    3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5]
    randomDrawLow5 = [3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,
    3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,
    3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,4,4,4,4,4,4]
    trialType = [1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,
    1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,
    1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,
    1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,
    1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0,1,1,1,1,0]
    probeTypePre = [1,2,1,2,1,2,3,1,2,3,1,2,3,1,2,3,1,2,3,1,2,3,1,2,3,1,2,3]
    probeType = [3,3]
    randomDrawProbe = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    probeIcon = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    normalRoundNum = 0
    probeRoundNum = 0
    # any trial involving shape 3 or 6 is only present 20% of probe trials

    probeType3 = [
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[0,5],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[3,0],[4,0],[5,0],[3,1],[4,1],[5,1],[3,2],[4,2],[5,2],
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[0,5],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[3,0],[4,0],[5,0],[3,1],[4,1],[5,1],[3,2],[4,2],[5,2],
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],[0,3],[0,4],[1,3],[1,4],[3,0],[4,0],[3,1],[4,1],
    [0,3],[0,4],[0,5],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[3,0],[4,0],[5,0],[3,1],[4,1],[5,1],[3,2],[4,2],[5,2]
    ]



class Subsession(BaseSubsession): # subsessions include pre-rating, trials, post-rating
    cellColors = models.StringField()
    cellColorsPartial = models.StringField()
    images = models.StringField()



def creating_session(subsession: Subsession):
    if subsession.round_number == 1:
        session = subsession.session
        random.seed(int(time.time() * 1000))
        session.vars['cellColorsPartial'] = random.sample(C.cellColorsPartial, k=len(C.cellColorsPartial))
        session.vars['cellColors'] = random.sample(C.cellColors, k=len(C.cellColors))
        session.vars['cellColors'] += session.vars['cellColorsPartial']
        session.vars['probeTypePre'] = random.sample(C.probeTypePre, k=len(C.probeTypePre))
        session.vars['probeType'] = random.sample(C.probeType, k=len(C.probeType))
        session.vars['probeType'] += session.vars['probeTypePre']
        session.vars['images'] = random.sample(C.images, k=len(C.images))
        session.vars['rewardLevel'] = random.sample(C.rewardLevel, k=len(C.rewardLevel))
        session.vars['randomDrawHigh'] = random.sample(C.randomDrawHigh, k=len(C.randomDrawHigh))
        session.vars['randomDrawLow'] = random.sample(C.randomDrawLow, k=len(C.randomDrawLow))
        session.vars['randomDrawHigh0'] = random.sample(C.randomDrawHigh0, k=len(C.randomDrawHigh0))
        session.vars['randomDrawHigh1'] = random.sample(C.randomDrawHigh1, k=len(C.randomDrawHigh1))
        session.vars['randomDrawHigh2'] = random.sample(C.randomDrawHigh2, k=len(C.randomDrawHigh2))
        session.vars['randomDrawLow3'] = random.sample(C.randomDrawLow3, k=len(C.randomDrawLow3))
        session.vars['randomDrawLow4'] = random.sample(C.randomDrawLow4, k=len(C.randomDrawLow4))
        session.vars['randomDrawLow5'] = random.sample(C.randomDrawLow5, k=len(C.randomDrawLow5))
        session.vars['randomDrawProbe'] = random.sample(C.randomDrawProbe, k=len(C.randomDrawProbe))
        session.vars['probeIcon'] = random.sample(C.probeIcon, k=len(C.probeIcon))
        session.vars['probeType3'] = random.sample(C.probeType3, k=len(C.probeType3))




class Group(BaseGroup): # group of players. this experiment only has 1 group composed of 3 players
    fullConsensus = models.BooleanField(initial=False)
    reward_left = models.FloatField(initial=0)
    reward_right = models.FloatField(initial=0)
    reward_left_string = models.StringField(initial='')
    reward_right_string = models.StringField(initial='')
    randomDraw = models.IntegerField(initial=0)
    randomAttentionKey = models.IntegerField(initial=0)
    attentionKey = models.IntegerField(initial=0)
    images_left = models.StringField(initial='')
    images_right = models.StringField(initial='')
    randomDrawProbe = models.IntegerField(initial=0)
    rewardLev = models.IntegerField(initial=0)
    probeTypeCurr = models.IntegerField(initial=0)
    probeColorLeft = models.StringField(initial='')
    probeColorRight = models.StringField(initial='')
    colors = models.StringField(initial='')
    images = models.StringField(initial='')




class Player(BasePlayer):
    chosBandit = models.StringField(initial='')
    fullConsensus = models.BooleanField(initial=False)
    socialLocation = models.StringField(initial='')
    placement = models.StringField(initial='')
    rewardWin = models.BooleanField()
    condition = models.StringField(initial='')
    cellColors = models.StringField(initial='')
    images = models.StringField(initial='')
    colorLeft = models.StringField(initial='')
    colorRight = models.StringField(initial='')
    name = models.StringField()
    player1_name = models.StringField()
    player2_name = models.StringField()
    player3_name = models.StringField()

    #timing data
    experiment_start_time = models.FloatField(blank=True)
    stimulus_onset_time = models.FloatField(blank=True)
    response_time = models.FloatField(blank=True)
    selection_highlight_time = models.FloatField(blank=True)  # same as response_time
    choice_wait_start_time = models.FloatField(blank=True)
    select_reveal_start_time = models.FloatField(blank=True)
    social_reveal_start_time = models.FloatField(blank=True)
    condition_reveal_start_time = models.FloatField(blank=True)
    reward_reveal_start_time = models.FloatField(blank=True)

    reaction_time = models.FloatField(blank=True)


# PAGES
class Instructions(Page):
    @staticmethod
    def vars_for_template(player: Player):
        group = player.group



class PreRating(Page):
    @staticmethod
    def vars_for_template(player: Player):
        group = player.group


class PreRatingWait(WaitPage):
    pass




class FixationProbe(Page):
    form_model = 'player'
    timeout_seconds = 1
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 0
    def vars_for_template(player: Player):
        group = player.group
        probeTrialNum = player.round_number//5
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        randomDrawProbe = session.vars['randomDrawProbe']
        probeType = session.vars['probeType']
        probeIcon = session.vars['probeIcon']
        probeType3 = session.vars['probeType3']
        probeTypeCurrent = probeType[probeTrialNum-1]
        randomDrawProbe = randomDrawProbe[probeTrialNum-1]
        group.probeTypeCurr = probeTypeCurrent
        if probeIcon[probeTrialNum-1] == 0:
            group.images_left, group.images_right = "moon", "moon"
        elif probeIcon[probeTrialNum-1] == 1:
            group.images_left, group.images_right = "star", "star"
        if probeType[probeTrialNum-1] == 1: # condition 1 v 3 (W+C vs W+D)
            if randomDrawProbe == 0:
                player.condition = '13'
                group.probeColorLeft = cellColors[0]
                group.probeColorRight = cellColors[2]
            elif randomDrawProbe == 1:
                player.condition = '31'
                group.probeColorLeft = cellColors[2]
                group.probeColorRight = cellColors[0]
        elif probeType[probeTrialNum-1] == 2: # condition 2 v 4 (L+C vs L+D)
            if randomDrawProbe == 0:
                player.condition = '24'
                group.probeColorLeft = cellColors[1]
                group.probeColorRight = cellColors[3]
            elif randomDrawProbe == 1:
                player.condition = '42'
                group.probeColorLeft = cellColors[3]
                group.probeColorRight = cellColors[1]
        elif probeType[probeTrialNum-1] == 3: #high reward vs low reward
            player.condition = '999'
            currProbe = probeType3[player.round_number-1]
            group.images_left = images[currProbe[0]]
            group.images_right = images[currProbe[1]]
        return dict(
            avatar = "images/person.png",
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            colorLeft = group.probeColorLeft,
            colorRight = group.probeColorRight
        )


class BlockIntermission(Page):

    @staticmethod
    def is_displayed(player):
        return player.round_number in [37, 75, 112]

class ProbeChoice(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 0
    def live_method(player, data):
            if 'timing_data' in data:
                player.stimulus_onset_time = float(data['timing_data']['stimulus_onset'])
                player.response_time = float(data['timing_data']['response_time'])
                player.selection_highlight_time = player.response_time
                player.reaction_time = float(data['timing_data']['reaction_time'])
                print(f"Received timing data: {data['timing_data']}")
            return {}
    def vars_for_template(player: Player):
        group = player.group
        probeTrialNum = player.round_number//5
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        randomDrawProbe = session.vars['randomDrawProbe']
        probeType = session.vars['probeType']
        probeIcon = session.vars['probeIcon']
        probeType3 = session.vars['probeType3']
        probeTypeCurrent = probeType[probeTrialNum-1]
        randomDrawProbe = randomDrawProbe[probeTrialNum-1]
        group.probeTypeCurr = probeTypeCurrent
        return dict(
            avatar = "images/person.png",
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            colorLeft = group.probeColorLeft,
            colorRight = group.probeColorRight
        )
    def before_next_page(player: Player, timeout_happened):
        player.chosBandit = player.chosBandit
        player.experiment_start_time = player.participant.vars.get('experiment_start_time')


class ProbeChoiceWait(WaitPage):
    template_name = 'multiplayer_app/ProbeChoiceWait.html'
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 0
    def vars_for_template(player):
        group = player.group
        chosBandit = player.chosBandit
        images_left,images_right = group.images_left,group.images_right
        probeTrialNum = player.round_number//5
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        randomDrawProbe = session.vars['randomDrawProbe']
        probeType = session.vars['probeType']
        probeIcon = session.vars['probeIcon']
        probeType3 = session.vars['probeType3']
        randomDrawProbe = randomDrawProbe[probeTrialNum-1]
        probeTypeCurrent = probeType[probeTrialNum-1]
        group.probeTypeCurr = probeTypeCurrent
        image_avatar = "person"
        return dict(
            avatar = "images/person.png",
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            colorLeft = group.probeColorLeft,
            colorRight = group.probeColorRight
        )
    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit
        )
    def after_all_players_arrive(group: Group):
        current_time = time.time()
        for player in group.get_players():
            experiment_start = player.participant.vars.get('experiment_start_time', current_time)
            player.choice_wait_start_time = current_time - experiment_start
    def before_next_page(player: Player, timeout_happened):
        player.chosBandit = player.chosBandit



class PlayersArriveWait(WaitPage):
    group_by_arrival_time = True
    body_text = """
                    Please wait and do not leave this page. If you are not matched into a group after 10 minutes, you will leave this page automatically.
                    """
    @staticmethod
    def is_displayed(player):
        return player.round_number == 1




class Fixation(Page):
    form_model = 'player'
    timeout_seconds = 1
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player: Player):
        group = player.group
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        rewardLevel = session.vars['rewardLevel']
        randomDrawHigh = session.vars['randomDrawHigh']
        randomDrawLow = session.vars['randomDrawLow']
        randomDrawHigh0 = session.vars['randomDrawHigh0']
        randomDrawHigh1 = session.vars['randomDrawHigh1']
        randomDrawHigh2 = session.vars['randomDrawHigh1']
        randomDrawLow3 = session.vars['randomDrawLow3']
        randomDrawLow4 = session.vars['randomDrawLow4']
        randomDrawLow5 = session.vars['randomDrawLow5']
        if rewardLevel[player.round_number-1] == 1: #high
            group.randomDraw = randomDrawHigh[player.round_number-1]
            group.images_left = images[group.randomDraw]
            group.rewardLev = rewardLevel[player.round_number-1]
            group.images_right = images[getattr(C, f"randomDrawHigh{group.randomDraw}")[player.round_number-1]]
        elif rewardLevel[player.round_number-1] == 0:
            group.randomDraw = randomDrawLow[player.round_number-1]
            group.images_left = images[group.randomDraw]
            group.rewardLev = rewardLevel[player.round_number-1]
            # determine which icons are shown:
            group.images_right = images[getattr(C, f"randomDrawLow{group.randomDraw}")[player.round_number-1]]
        group.images_left = group.images_left
        group.images_right = group.images_right
        return dict(
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
        )


class Choice(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def live_method(player, data):
        if 'timing_data' in data:
            player.stimulus_onset_time = float(data['timing_data']['stimulus_onset'])
            player.response_time = float(data['timing_data']['response_time'])
            player.selection_highlight_time = player.response_time
            player.reaction_time = float(data['timing_data']['reaction_time'])
            print(f"Received timing data: {data['timing_data']}")
        return {}
    def vars_for_template(player: Player):
        group = player.group
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        rewardLevel = session.vars['rewardLevel']
        colorArray = cellColors
        group.colors = ','.join(colorArray)
        group.images = ','.join(images)
        images_left,images_right = group.images_left,group.images_right
        image_avatar = "person"
        return dict(
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            avatar = "images/{}.png".format(image_avatar),
        )

    def before_next_page(player: Player, timeout_happened):
        if player.round_number == 1:
            start_time = time.time()
            player.participant.vars['experiment_start_time'] = start_time

        player.experiment_start_time = player.participant.vars.get('experiment_start_time')



class ChoiceWait(WaitPage):
    template_name = 'multiplayer_app/ChoiceWait.html'
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player):
        group = player.group
        chosBandit = player.chosBandit
        images_left,images_right = group.images_left,group.images_right
        session = player.session
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        rewardLevel = session.vars['rewardLevel']
        group.rewardLev = rewardLevel[player.round_number-1]
        image_avatar = "person"
        if rewardLevel[player.round_number-1] == 1: #high
            group.reward_left = abs(round(random.gauss(450, 150) / 100, 2))
            group.reward_right = abs(round(random.gauss(450, 150) / 100, 2))
            diff = abs(group.reward_left-group.reward_right)
            if diff <= 0.1:
                chose = random.choice((group.reward_left, group.reward_right))
                if chose == group.reward_left:
                    group.reward_left = group.reward_left + .2
                elif chose == group.reward_right:
                    group.reward_right = group.reward_right + .2
            group.reward_left_string = str("%.2f" % group.reward_left)
            group.reward_right_string = str("%.2f" % group.reward_right)

        elif rewardLevel[player.round_number-1] == 0:
            group.reward_left = abs(round(random.gauss(200, 150) / 100, 2))
            group.reward_right = abs(round(random.gauss(200, 150) / 100, 2))
            diff = abs(group.reward_left-group.reward_right)
            if diff <= 0.1:
                chose = random.choice((group.reward_left, group.reward_right))
                if chose == group.reward_left:
                    group.reward_left = group.reward_left + .2
                elif chose == group.reward_right:
                    group.reward_right = group.reward_right + .2
            group.reward_left_string = str("%.2f" % group.reward_left)
            group.reward_right_string = str("%.2f" % group.reward_right)
            reward_left = group.reward_left
            reward_right = group.reward_right
        return dict(
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            avatar = "images/{}.png".format(image_avatar)
        )

    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit
        )

    def after_all_players_arrive(group: Group):
        player_lists = group.get_players()
        player1, player2, player3 = player_lists[0], player_lists[1], player_lists[2]
        if player1.chosBandit == "37":
            if player2.chosBandit == "37":
                if player3.chosBandit == "37": # 1,2,3 v
                    group.fullConsensus = True
                    for i in range (1,4):
                        locals()[f"player{i}"].payoff = C.payoffFullCons
                        locals()[f"player{i}"].socialLocation = "left"
                        locals()[f"player{i}"].placement = "1"
                elif player3.chosBandit == "39": # 1,2 v 3
                    player1.payoff,player2.payoff,player3.payoff = C.payoffHalfCons,C.payoffHalfCons,C.payoffDiss
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "left","left","right"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "2" # LLR
            elif player2.chosBandit == "39":
                if player3.chosBandit == "37": # 1,3 v 2
                    player1.payoff,player2.payoff,player3.payoff = C.payoffHalfCons,C.payoffDiss,C.payoffHalfCons
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "left","right","left"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "3" # LRL
                elif player3.chosBandit == "39": # 1 v 2,3
                    player1.payoff,player2.payoff,player3.payoff = C.payoffDiss,C.payoffHalfCons,C.payoffHalfCons
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "left","right","right"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "4" # LRR
        elif player1.chosBandit == "39":
            if player2.chosBandit == "37":
                if player3.chosBandit == "37": # 2,3 v 1
                    player1.payoff,player2.payoff,player3.payoff = C.payoffDiss,C.payoffHalfCons,C.payoffHalfCons
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "right","left","left"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "5" # RLL
                elif player3.chosBandit == "39": # 2 v 1,3
                    player1.payoff,player2.payoff,player3.payoff = C.payoffHalfCons,C.payoffDiss,C.payoffHalfCons
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "right","left","right"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "6" # RLR
            elif player2.chosBandit == "39":
                if player3.chosBandit == "37": # 3 v 1,2
                    player1.payoff,player2.payoff,player3.payoff = C.payoffHalfCons,C.payoffHalfCons,C.payoffDiss
                    player1.socialLocation,player2.socialLocation,player3.socialLocation = "right","right","left"
                    group.fullConsensus = False
                    for i in range (1,4):
                        locals()[f"player{i}"].placement = "7" # RRL
                elif player3.chosBandit == "39": # v 1,2,3
                    for i in range (1,4):
                        locals()[f"player{i}"].payoff = C.payoffFullCons
                        locals()[f"player{i}"].socialLocation = "right"
                        locals()[f"player{i}"].placement = "8" # RRR
                    group.fullConsensus = True
        current_time = time.time()
        for player in group.get_players():
            experiment_start = player.participant.vars.get('experiment_start_time', current_time)
            player.choice_wait_start_time = current_time - experiment_start




class SelectReveal(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    timeout_seconds = 1
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player: Player):
        group = player.group
        chosBandit = player.chosBandit
        session = player.session
        images_left,images_right = group.images_left,group.images_right
        rewardLevel = session.vars['rewardLevel']
        group.rewardLev = rewardLevel[player.round_number-1]
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        image_avatar = "person"
        if player.chosBandit == "37":
            if group.reward_left > group.reward_right:
                player.rewardWin = True
            elif group.reward_left < group.reward_right:
                player.rewardWin = False
        elif player.chosBandit == "39":
            if group.reward_left < group.reward_right:
                player.rewardWin = True
            elif group.reward_left > group.reward_right:
                player.rewardWin = False

        return dict(
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            avatar = "images/{}.png".format(image_avatar)
        )
    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit,
        )
    def before_next_page(player: Player, timeout_happened):
        current_time = time.time()
        experiment_start = player.participant.vars.get('experiment_start_time', current_time)
        player.select_reveal_start_time = current_time - experiment_start



class SocialReveal(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    timeout_seconds = 1.5

    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player: Player):
        group = player.group
        session = player.session
        chosBandit = player.chosBandit
        players,others = group.get_players(),player.get_others_in_group()
        images_left,images_right = group.images_left,group.images_right
        image_avatar = "person"
        player.player1_name,player.player2_name,player.player3_name = players[0].participant.name,players[1].participant.name,players[2].participant.name
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        if player.rewardWin == True:
            if player.payoff == 0:
                player.condition = '3'
                player.colorLeft,player.colorRight = cellColors[2],cellColors[2]
                return dict(
                    imageLeft = "images/{}.png".format(group.images_left),
                    imageRight = "images/{}.png".format(group.images_right),
                    colorLeft = cellColors[2],
                    colorRight = cellColors[2],
                    avatar = "images/{}.png".format(image_avatar)
                )
            else:
                if group.fullConsensus == 1:
                    player.condition = '1'
                    player.colorLeft,player.colorRight = cellColors[0],cellColors[0]
                    return dict(
                        imageLeft = "images/{}.png".format(group.images_left),
                        imageRight = "images/{}.png".format(group.images_right),
                        colorLeft = cellColors[0],
                        colorRight = cellColors[0],
                        avatar = "images/{}.png".format(image_avatar)
                    )
                else:
                    player.condition = '1_partial'
                    player.colorLeft,player.colorRight = cellColors[4],cellColors[4]
                    return dict(
                        imageLeft = "images/{}.png".format(group.images_left),
                        imageRight = "images/{}.png".format(group.images_right),
                        colorLeft = cellColors[4],
                        colorRight = cellColors[4],
                        avatar = "images/{}.png".format(image_avatar)
                    )
        elif player.rewardWin == False:
            if player.payoff == 0:
                player.condition = '4'
                player.colorLeft,player.colorRight = cellColors[3],cellColors[3]
                return dict(
                    imageLeft = "images/{}.png".format(group.images_left),
                    imageRight = "images/{}.png".format(group.images_right),
                    colorLeft = cellColors[3],
                    colorRight = cellColors[3],
                    avatar = "images/{}.png".format(image_avatar)
                )
            else:
                if group.fullConsensus == 1:
                    player.condition = '2'
                    player.colorLeft,player.colorRight = cellColors[1],cellColors[1]
                    return dict(
                        imageLeft = "images/{}.png".format(group.images_left),
                        imageRight = "images/{}.png".format(group.images_right),
                        colorLeft = cellColors[1],
                        colorRight = cellColors[1],
                        avatar = "images/{}.png".format(image_avatar)
                    )
                else:
                    player.condition = '2_partial'
                    player.colorLeft,player.colorRight = cellColors[5],cellColors[5]
                    return dict(
                        imageLeft = "images/{}.png".format(group.images_left),
                        imageRight = "images/{}.png".format(group.images_right),
                        colorLeft = cellColors[5],
                        colorRight = cellColors[5],
                        avatar = "images/{}.png".format(image_avatar)
                    )
        return dict(
            avatar = "images/{}.png".format(image_avatar),
            avatar_2 = "images/{}.png".format(image_avatar),
            avatar_3 = "images/{}.png".format(image_avatar)
        )


    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit,
            placement = player.placement,
            playerid = player.id_in_group,
            name = player.participant.name,
            condition = player.condition,
            rewardWin = player.rewardWin
        )

    def before_next_page(player: Player, timeout_happened):
        current_time = time.time()
        experiment_start = player.participant.vars.get('experiment_start_time', current_time)
        player.social_reveal_start_time = current_time - experiment_start



class ConditionReveal(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    timeout_seconds = 2

    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player: Player):
        group = player.group
        session = player.session
        reward_left,reward_right = group.reward_left,group.reward_right
        image_avatar = "person"
        players,others = group.get_players(),player.get_others_in_group()
        images_left,images_right = group.images_left,group.images_right
        player.player1_name,player.player2_name,player.player3_name = players[0].participant.name,players[1].participant.name,players[2].participant.name
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        return dict(
            avatar = "images/{}.png".format(image_avatar),
            avatar_2 = "images/{}.png".format(image_avatar),
            avatar_3 = "images/{}.png".format(image_avatar),
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            colorLeft = player.colorLeft,
            colorRight = player.colorRight
        )
        if player.chosBandit == "37":
            if group.reward_left > group.reward_right:
                group.reward_right = 0
            elif group.reward_left < group.reward_right:
                group.reward_left = 0
        elif player.chosBandit == "39":
            if group.reward_left < group.reward_right:
                group.reward_left = 0
            elif group.reward_left > group.reward_right:
                group.reward_right = 0

        group.reward_left_string = str("%.2f" % group.reward_left)
        group.reward_right_string = str("%.2f" % group.reward_right)
    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit,
            placement = player.placement,
            playerid = player.id_in_group,
            name = player.participant.name
        )
    def before_next_page(player: Player, timeout_happened):
        current_time = time.time()
        experiment_start = player.participant.vars.get('experiment_start_time', current_time)
        player.condition_reveal_start_time = current_time - experiment_start




class RewardReveal(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    timeout_seconds = 2
    @staticmethod
    def is_displayed(player):
        return C.trialType[player.round_number-1] == 1
    def vars_for_template(player: Player):
        group = player.group
        session = player.session
        chosBandit = player.chosBandit
        image_avatar = "person"
        players,others = group.get_players(),player.get_others_in_group()
        images_left,images_right = group.images_left,group.images_right
        player.player1_name,player.player2_name,player.player3_name = players[0].participant.name,players[1].participant.name,players[2].participant.name
        cellColors = session.vars['cellColors']
        images = session.vars['images']
        rewardLevel = session.vars['rewardLevel']
        group.reward_left_string = str("%.2f" % group.reward_left)
        group.reward_right_string = str("%.2f" % group.reward_right)
        return dict(
            avatar = "images/{}.png".format(image_avatar),
            avatar_2 = "images/{}.png".format(image_avatar),
            avatar_3 = "images/{}.png".format(image_avatar),
            imageLeft = "images/{}.png".format(group.images_left),
            imageRight = "images/{}.png".format(group.images_right),
            colorLeft = player.colorLeft,
            colorRight = player.colorRight
        )
    def js_vars(player):
        return dict(
            chosBandit=player.chosBandit,
            placement = player.placement,
            playerid = player.id_in_group,
            name = player.participant.name
        )
    def before_next_page(player: Player, timeout_happened):
        current_time = time.time()
        experiment_start = player.participant.vars.get('experiment_start_time', current_time)
        player.reward_reveal_start_time = current_time - experiment_start



class PostRating(Page):
    form_model = 'player'
    form_fields = ['chosBandit']
    @staticmethod
    def vars_for_template(player: Player):
        group = player.group



class PostRatingWait(WaitPage):
    pass



class Debrief(Page):
    pass



class ThankYou(Page):
    pass


page_sequence = [FixationProbe, ProbeChoice, ProbeChoiceWait, BlockIntermission, Fixation, Choice, ChoiceWait, SelectReveal, SocialReveal, ConditionReveal, RewardReveal]


"""
def custom_export(players):
    #header row
    yield ['participantSessionId', 'participantNum', 'roundNum', 'payoffCons', 'choice', 'groupFullCons',
    'rewardWin', 'condition','rewardLeft', 'rewardRight', 'imageLeft', 'imageRight', 'rewardLevel', 'ProbeType', "colors", "shapes"]
    for p in players:
        participant = p.participant
        session = p.session
        subsession = p.subsession
        group = p.group
        yield [participant.id_in_session, participant.code, subsession.round_number, p.payoff,
        p.chosBandit, group.fullConsensus, p.rewardWin, p.condition, group.reward_left,
        group.reward_right, group.images_left, group.images_right, group.rewardLev, group.probeTypeCurr, session.vars['cellColors'], session.vars['images']]

 """

def custom_export(players):
    yield ['participantSessionId', 'participantNum', 'roundNum', 'payoffCons', 'choice', 'groupFullCons',
    'rewardWin', 'condition','rewardLeft', 'rewardRight', 'imageLeft', 'imageRight', 'rewardLevel', 'ProbeType', "colors", "shapes",
    'experiment_start_time', 'stimulus_onset_time', 'stimulus_duration', 'response_onset_time', 'response_duration',
    'selection_highlight_onset_time', 'selection_highlight_duration', 'choice_wait_onset_time', 'choice_wait_duration',
    'social_reveal_onset_time', 'social_reveal_duration', 'condition_reveal_onset_time', 'condition_reveal_duration',
    'reward_reveal_onset_time', 'reward_reveal_duration', 'reaction_time']

    for p in players:
        participant = p.participant
        session = p.session
        subsession = p.subsession
        group = p.group
        stimulus_duration = p.response_time - p.stimulus_onset_time if p.response_time and p.stimulus_onset_time else None
        selection_highlight_duration = p.choice_wait_start_time - p.selection_highlight_time if p.choice_wait_start_time and p.selection_highlight_time else None
        choice_wait_duration = p.social_reveal_start_time - p.choice_wait_start_time if p.social_reveal_start_time and p.choice_wait_start_time else None
        social_reveal_duration = p.condition_reveal_start_time - p.social_reveal_start_time if p.condition_reveal_start_time and p.social_reveal_start_time else None
        condition_reveal_duration = p.reward_reveal_start_time - p.condition_reveal_start_time if p.reward_reveal_start_time and p.condition_reveal_start_time else None

        yield [participant.id_in_session, participant.code, subsession.round_number, p.payoff,
        p.chosBandit, group.fullConsensus,
        p.rewardWin, p.condition, group.reward_left,
        group.reward_right, group.images_left, group.images_right, group.rewardLev, group.probeTypeCurr,
        session.vars['cellColors'], session.vars['images'],
        p.experiment_start_time, p.stimulus_onset_time, stimulus_duration, p.response_time, 0.05,
        p.selection_highlight_time, selection_highlight_duration, p.choice_wait_start_time, choice_wait_duration,
        p.social_reveal_start_time, social_reveal_duration, p.condition_reveal_start_time, condition_reveal_duration,
        p.reward_reveal_start_time, 2.0, p.reaction_time]

