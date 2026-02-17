#
#  Import LIBRARIES
import asyncio
from dataclasses import dataclass

import flet as ft

#  Import FILES
#  ______________________
#


@dataclass
# @ft.Observable
# class AppState():
class AppState(ft.Observable):
    counter: float

    async def start_counter(self) -> None:
        self.counter = 0
        for _ in range(0, 10):
            self.counter += 0.1
            await asyncio.sleep(delay=0.5)

        print("Done")


@ft.component
def app() -> list[ft.Control]:
    state, _ = ft.use_state(AppState(counter=0))  # type: ignore

    return [
        ft.ProgressBar(value=state.counter),
        ft.Button(content="Run!", on_click=state.start_counter),
    ]


ft.run(lambda page: page.render(component=app))  # type: ignore
