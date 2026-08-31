import json
import os
from typing import Optional


MEMORY_FILE = "agent_memory.json"


class AgentMemory:

    def __init__(self):

        self.history = []

        self.load()


    def load(self):

        if not os.path.exists(MEMORY_FILE):

            self.history = []

            return

        try:

            with open(
                MEMORY_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                self.history = json.load(file)

        except (
            json.JSONDecodeError,
            OSError
        ):

            self.history = []


    def save(self):

        with open(
            MEMORY_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.history,
                file,
                indent=4,
                ensure_ascii=False
            )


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

        self.save()


    def get_recent(
        self,
        limit: int = 5
    ):

        return self.history[-limit:]


    def clear(self):

        self.history = []

        self.save()


memory = AgentMemory()