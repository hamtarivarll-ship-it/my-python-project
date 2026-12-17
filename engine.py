class Qustions:
    def __init__(self,text,options,correct):
        self._text=text
        self._options=options
        self._correct=correct
    @property
    def text(self):
        return self._text
    @property
    def options(self):
        return self._options
    @property
    def correct(self):
        return self._correct
    def is_correct(self,choice):
        return choice.strip().upper()==self._correct
    def correct_text(self):
        return self._options["ABCD".index(self._correct)]

class RoundResult:
    def __init__(self,status,points):
        self._status=status
        self._points=points
    @property
    def status(self):
            return self._status
    @property
    def points(self):
            return self._points
    def add_bonus(self,amount):
        """امتیاز اضافه — تنها راهِ مجاز برای عوض‌کردن points."""
        self._points+=amount
ROUNDS=3
TIME_LIMIT=30
POINTS=10
SPEED_BONUS=3
class Match:
    def __init__(self,player1,player2,questions):
        self._players = [player1,player2]
        self._questions=(questions)
        self._scores={player1:0,player2:0}
        self._round=0
        self._answers={}

    @property
    def players(self):
        return (self._players)
    
    @property
    def round(self):
        return self._round
    
    def score_of(self,player):
        return self._scores[player]

    
    def answer_of(self,player):
        """گزبنه ای که زده چند ثانیه طول میکشد"""     
        return self._answers[player]

    
    def start_round(self):
        """شروع راند بعدی و برگرداندن سؤال آن."""
        self._round +=1
        self._answers = {}
        return self._questions[self._round-1]

    
    def submit(self,player,choice,elapsed)->None :
        """چند ثانیه طول میکشد .elapsed جواب یک بازیکن را ثبت کند"""
        self._answers[player]=(choice,elapsed)

    def is_over(self):
        """بررسی اتمام بازی """
        return self._round >= ROUNDS

    
    def winner(self):
        """نمایش برنده. در صورت مساوی هیچکدام را برمیگرداند"""

        player1,player2=self._players
        if self._scores[player1]==self._scores[player2]:
            return None
        if self._scores[player1]>self._scores[player2]:
            return player1
        return player2
        

    def resolve_round(self):
        """برای ثبت نتیجه بازی """
        question=self._questions[self._round-1]
        result={}
        correct_players=[]

        # ۱) درست بود، غلط بود، یا دیر؟
        for player in self._players:
            choice,elapsed = self._answers[player]

            if elapsed >TIME_LIMIT:
                result[player]=RoundResult("too_late",0)
            elif question.is_correct(choice):
                result[player]=RoundResult("correct",POINTS)
                correct_players.append(player)
            else:
                result[player]=RoundResult("wrong",0)

        # ۲) بونوس سرعت: بین درست‌جواب‌ها، سریع‌ترین
        if correct_players:
            fastest=correct_players[0]
            for player in correct_players:
                if self._answers[player][1] < self._answers[fastest][1]:
                    fastest=player
            result[fastest].add_bonus(SPEED_BONUS)
        
         # ۳) امتیازها را جمع کن  ← اینجا، *داخل* موتور، مجاز است

        for player in self._players:
            self._scores[player]+=result[player].points

        return result
            
