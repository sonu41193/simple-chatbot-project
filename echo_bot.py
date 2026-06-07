# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

from botbuilder.core import ActivityHandler, MessageFactory, TurnContext
from botbuilder.schema import ChannelAccount


class EchoBot(ActivityHandler):

    async def on_members_added_activity(
        self, members_added: [ChannelAccount], turn_context: TurnContext
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity(
                    "Hello and welcome to my chatbot!"
                )

    async def on_message_activity(self, turn_context: TurnContext):

        user_input = turn_context.activity.text.lower()

        if user_input == "hello":
            await turn_context.send_activity(
                "Hello! How can I help you today?"
            )

        elif user_input == "hows the weather today":
            await turn_context.send_activity(
                "Weather looks good today!"
            )

        elif user_input == "whats the temperature like ?":
            await turn_context.send_activity(
                "today is 70 f"
            )

        elif user_input == "ok bye":
            await turn_context.send_activity(
                "Goodbye! Have a great day."
            )

        else:
            await turn_context.send_activity(
                "Sorry, I do not understand that command."
            )