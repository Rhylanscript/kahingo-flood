# src/kahoot_client.py

import asyncio
import json
import random
import requests

from websockets import connect
from config import MIN_ANSWER_DELAY, MAX_ANSWER_DELAY

class KahootClient:
    def __init__(self, pin: str, name: str) -> None:

        self.pin = pin
        self.name = name

        self.session_token = None
        self.ws = None

        self.running = True

    async def reserve_session(self) -> bool:
        try:
            r = requests.get(f"https://kahoot.it/reserve/session/{self.pin}")
            if r.status_code != 200:
                print(f"[{self.name}] Reserve failed: {r.status_code}")
                return False
            
            data = r.json()
            self.session_token = data.get("token") or data.get("sessionToken")

            # challenge handling (kahoot does weird things sometimes)
            challenge = data.get("challenge")
            if challenge:
                try:
                    # basic placeholder for now
                    # TODO: Look into kahoot challenges from open-source like kahoot-py
                    self.session_token = eval(str(challenge).replace("Kahoot!", "0"))
                except:
                    pass

            print(f"[{self.name}] Session reserved!")
            return True
        
        except Exception as e:
            print(f"[{self.name}] Reserve Error {e}")
            return False
        
    async def connect_and_join(self) -> bool:
        if not await self.reserve_session():
            return False
        
        ws_url = f"wss://kahoot.it/cometd/{self.pin}/{self.session_token}"
        try:
            self.ws = await connect(ws_url)
            print(f"[{self.name}] Websocket successfully connected!")

            # handshake packet
            handshake = [{
                "id": "1",
                "version": "1.0",
                "channel": "/meta/handshake",
                "supportedConnectionTypes": [ "websocket" ],
                "advice": {
                    "timeout": 60000, 
                    "interval": 0
                },
                "ext": { "cometdToken": self.session_token }
            }]
            await self.ws.send(json.dumps(handshake))

            # join packet
            join_packet = [{
                "channel": "/service/controller",
                "data": {
                    "type": "join",
                    "nick": self.name,
                    "gameid": self.pin,
                    "host": "kahoot.it"
                },
                "id": "2"
            }]
            await self.ws.send(json.dumps(join_packet))
            print(f"[{self.name}] Joined lobby")

            return True

        except Exception as e:
            print(f"[{self.name}] Connect/Join failed: {e}")
            return False
        
    async def handle_messages(self) -> None:
        while self.running:
            try:
                message = await self.ws.recv()
                data_list = json.loads(message)

                for msg in data_list if isinstance(data_list, list) else [data_list]:
                    if isinstance(msg, dict):
                        data = msg.get("data", {})
                        if data.get("type") == "question":
                            await asyncio.sleep(random.uniform(MIN_ANSWER_DELAY, MAX_ANSWER_DELAY))
                            await self.send_random_answer(data)
            
            except Exception:
                # connection probably died so break from loop
                break

    async def send_random_answer(self, question_data: dict) -> None:
        choices = question_data.get("choices") or question_data.get("answers")
        if not choices: return
        choice = random.randint(0, len(choices) - 1)

        answer_packet = [{
            "channel": "/service/controller",
            "data": {
                "type": "answer",
                "choice": choice,
                "questionId": question_data.get("questionId") or question_data.get("id")
            },
            "id": str(random.randint(10, 999))
        }]

        try:
            await self.ws.send(json.dumps(answer_packet))
            print(f"[{self.name}] Random answer -> {choice}")
        except:...

    async def start(self) -> None:
        if await self.connect_and_join():
            await self.handle_messages()