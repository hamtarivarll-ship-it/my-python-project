import json
import random
import sys
from log_text import  logger
from engine import Qustions,ROUNDS
from pathlib import Path

def app_dir()->Path:
     if getattr(sys ,"frozen",False):
          return Path(sys.exectutable).parent
     return Path(__file__).parent



QUESTION_PATH=app_dir()/"question.json"
LEADERBOARD_PATH = app_dir()/"LEADERBOARD.json"
class QuestionBank:
    def __init__(self,path:str=QUESTION_PATH)-> None:
        try:
            with open(path,encoding="utf-8") as f : raw = json.load(f)
        except FileNotFoundError:
            logger.error("Required file not found")
            print("Required file not found")
        except Exception:
            logger.exception("Unexpected error occurred")
            print("خظای ناشناخته")
            
        self._question:list[Qustions]=[]
        for item in raw:
            self._question.append(Qustions(item["text"],
                                           item["option"],
                                           item["correct"]))

            
    def count(self)->int:
        return len(self._question)
    
    
    def pick(self,n:int=ROUNDS)->list[Qustions]:
        """سوال تصادفی ، بدون تکرار -پس هر مسابقه فرق میکند """
        if self.count()<n:
            raise ValueError(
                f"بانک سوال {self.count()}سوال دارد ؛برای یک مسابقه {n}سوال لازم است"

            )
        return random.sample(self._question,n)

class ScoreBoard:
    def __init__(self,path:str = LEADERBOARD_PATH):
        self._path=Path(path)
        self._data={}

        if self._path.exists():
            try:
                with open(self._path,encoding="utf-8")as f:
                    self._data=json.load(f)
            except FileNotFoundError:
                    logger.error("Required file not found")
                    print("Required file not found")
            except Exception:
                    logger.exception("Unexpected error occurred")
                    print("خظای ناشناخته")
                    
    def is_empty(self)->bool:
        return not self._data

    def record(self,winner,player1,score1,player2,score2)->None:
        """نتیجه یک مسابقه را ث(بت و همان لحظه ذخیره میکند"""
        for name,points in [(player1,score1),(player2,score2)]:
            if name not in self._data:
                    self._data[name]={"wins":0,"points":0}
            self._data[name]["points"]+=points
        if winner is not None:
            self._data[winner]["wins"]+=1
        self._save()
            
    def top(self, n: int = 5) -> list[tuple[str, dict[str, int]]]:
        return sorted(
            self._data.items(),
            key=lambda item: (item[1]["wins"], item[1]["points"]),
            reverse=True,
        )[:n]

    def _save(self)->None:
        with open(self._path,"w",encoding="utf-8") as f:
             json.dump(self._data,f,ensure_ascii=False,indent=2)

 