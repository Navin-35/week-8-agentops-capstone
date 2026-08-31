from typing import Optional


class AgentMemory:

    def __init__(self):

        self.history: list[dict] = []


    def add_interaction(
        self,
        user_request: str,
        final_answer: str
    ):

        self.history.append(
            {
                "user_request": user_request,
                "final_answer": final_answer,
            }
        )


    def get_recent(
        self,
        limit: int = 5
    ) -> list[dict]:

        return self.history[-limit:]


    def clear(self):

        self.history.clear()


memory = AgentMemory()