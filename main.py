from drafter import *
from drafter import Picture
from dataclasses import dataclass
set_website_title("Shitty Pixel Car Garage")
set_site_information(
    author="Isabella Trevino",
    description="Make really bad pixel art of car.",
    sources="Thanks to the Drafter docs and my study group.",
    planning="",
    links=[]
)
#hide_debug_information()
set_website_framed(False)
set_website_style("98")
"""

SHITTY PIXEL CAR GARAGE
-----------------------
Welcome to the worst car garage in the world. Ya got 6 paint colors to choose from, four models,
and they all look like crap. As an act of good faith, there are limited modifications that
make your shitboxes look moderately better, but
honestly its all hot garbage.
"""
@dataclass
class Car:
    body: list[str]
    color: str
    name: str
    model: str
@dataclass
class State:
    garage: list[Car]
    latest_car: Car
    drawn_car: Picture
    car_color: str
    bmess_index: int
    smess_index: int
    vmess_index: int
    tmess_index: int

CARS = {
"sports": [
"        BBBBBBBBBBBBBBBBB          ",
"      BBBBBBBBBBBWWWWWWWWW         ",
"    BBBBBBBBBBBBBBWWWWWWWWWWW",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBTTTTTBBBBBBBBBBBBBBTTTTTBBBBBBB",
"  BBBTTTTTTTBBBBBBBBBBBBTTTTTTTBBB",
"     TTTTTTT            TTTTTTT",
"      TTTTT              TTTTT"
    ],
"truck": [
"                     BBBBBBBBBBBBBB",
"                    BBBBBBBBBWWWWWBW",
"                    BBBBBBBBBWWWWWWBW",
"                    BBBBBBBBBWWWWWWWBW",
"                    BBBBBBBBBWWWWWWWWBW",
"  BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
" BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTBBBBBBBB",
"BBBBBBTTTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTTTBBBBBBB",
"      TTTTTTTT                         TTTTTTTT",
"      TTTTTTTT                         TTTTTTTT",
"       TTTTTT                           TTTTTT"    ],
"van": [
"  BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
" BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBWWWWWWWWBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBWWWWWWWWWBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBWWWWWWWWWWBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBWWWWWWWWWWWBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBTTTTTBBBBBBBBBBBBBBBBBBBBBBBTTTTTBBBBBBB",
"    TTTTTTT                     TTTTTTT",
"    TTTTTTT                     TTTTTTT",
"     TTTTT                       TTTTT"
    ],
"decal_van": [
"  BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
" BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBWWWWWWWWBB",
"BBBBBBBBBBUUBBBBBHBBBBBBBBWWWWWWWWWBB",
"BBBBBBBBBBMUUBBBHBBBBBBBBBWWWWWWWWWWBB",
"BBBBBBBBBMMUUUUUBBBBBBBBBBWWWWWWWWWWWBBB",
"BBBBBBBBMMMUUTUUUUUUBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBMMMMMUUUUUUUUUBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBMMMMMUUUUUBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBTTTTTBBBBBBBBBBBBBBBBBBBBBBBTTTTTBBBBBBB",
"    TTTTTTT                     TTTTTTT",
"    TTTTTTT                     TTTTTTT",
"     TTTTT                       TTTTT"
],
"bus": [
"   BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"   BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"  BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
" BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWBBBBBBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWWBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWWWBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWWWWBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWWWWWBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTBBBBBBB",
"    TTTTTTT                                                                       TTTTTTT",
"    TTTTTTT                                                                       TTTTTTT",
"     TTTTT                                                                         TTTTT"
],
"fullbus": [
"   BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"   BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"  BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
" BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBWWWWWWWWWBBBBBWWWWWWWWWWWWBBBBBBBB",
"BBBBBBBBWWWYYYWWWBBWWWTTTWWWBBWWWDDDWWWBBWWWDDDWWWBBWWWTTTWWWBBBBBWWWWWWWWWWWWWBBB",
"BBBBBBBBWWWPPPWWWBBWWWDDDWWWBBWWWPPPWWWBBWWWVVVWWWBBWWWEEEWWWBBBBBWWWWWWWWWWWWWWBBB",
"BBBBBBBBWWWPPPWWWBBWWWDDDWWWBBWWWPPPWWWBBWWWVVVWWWBBWWWEEEWWWBBBBBWWWWWWWWWWWWWWWBBB",
"BBBBBBBBWWSSSSSWWBBWWFFFFFWWBBWWLLLLLWWBBWWSSSSSWWBBWWFFFFFWWBBBBBWWWWWWWWWWWWWWWWBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBHHHHH",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTBBBBBBB",
"    TTTTTTT                                                                       TTTTTTT",
"    TTTTTTT                                                                       TTTTTTT",
"     TTTTT                                                                         TTTTT"
]
}


@route
def index(state: State)->Page:
    content = [
        Header("Shitty Pixel Car Garage"),
        "Choose a shit-box\n",
        Button("Vroom Car", "make_sports"),
        Button("Truk","make_truck"),
        Button("Mom van","make_van"),
        Button("SkooBus","make_bus"),
        Header("Your Garage:")
        ]
    if not state.garage:
        content.append(Div("wow such empty"))
    for i, car in enumerate(state.garage):
        content.append(change_border(Image(
            color_car(car, car.color)),"3px solid black"))
        content.append(Div(change_text_size(car.name,"20px")))
    return Page(
        state, content)

@route                
def make_sports(state: State):
    """
    Description: Takes the user's selection (sports car) and sets it as
    the latest car in state so that it can be updated in later customization
    functions. Gives choice of body paint colors.

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the selection of options for car body paint color
    """
    state.latest_car = Car(CARS["sports"].copy(),"","nameless shit-box","sports")
    return Page(
        state, [
        change_margin(Div("Choose a body paint color"),"12px"),
        RadioButtonGroup("car_color", ["Yellow","Green","Blue","Red","Pink","Black","Orange"]),
        Button("Apply","choose_color")
        ])



@route                
def make_truck(state: State):
    """
    Description: Takes the user's selection (truck) and sets it as
    the latest car in state so that it can be updated in later customization
    functions. Gives choice of body paint colors.

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the selection of options for car body paint color
    """
    state.latest_car = Car(CARS["truck"].copy(),"","nameless shit-box","truck")
    return Page(
        state, [
        change_margin(Div("Choose a body paint color"),"12px"),
        RadioButtonGroup("car_color", ["Yellow","Green","Blue","Red","Pink","Black","Orange"]),
        Button("Apply","choose_color")
        ])
@route                
def make_van(state: State):
    """
    Description: Takes the user's selection (van) and sets it as
    the latest car in state so that it can be updated in later customization
    functions. Gives choice of body paint colors.

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the selection of options for car body paint color
    """
    state.latest_car = Car(CARS["van"].copy(),"","nameless shit-box","van")
    return Page(
        state, [
        change_margin(Div("Choose a body paint color"),"12px"),
        RadioButtonGroup("car_color", ["Yellow","Green","Blue","Red","Pink","Black","Orange"]),
        Button("Apply","choose_color")
        ])
@route
def make_bus(state: State):
    """
    Description: Takes the user's selection (bus) and sets it as
    the latest car in state so that it can be updated in later customization
    functions. Gives choice of body paint colors.

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the selection of options for car body paint color
    """
    state.latest_car = Car(CARS["bus"].copy(),"","detention center transport","bus")
    return Page(
        state, [
        change_margin(Div("Choose a body paint color"),"12px"),
        RadioButtonGroup("car_color", ["Yellow","Green","Blue","Red","Pink","Black","Orange"]),
        Button("Apply","choose_color")
        ])
bus_messages = ["but can your stang haul THIS MUCH ass?\n","Martha why did we have so many kids\n","please let this be a normal field trip\n","that'll be two dollars\n","where does it go? nobody knows\n"]
sports_messages = ["NeEEeEEoOWWWWW\n","kachow\n","she's hp maxxing","i am speed (Pixar please don't sue me)\n","the only way to improve this is some dumb-ass underglow\n"]
truck_messages = ["now that's a TRUK\n","country roooooaaads\n","ford eff wun fitty\n","murica\n"]
van_messages = ["wow so hip\n","ready for soccer practice\n","bringing the orange slices and kaprisuns\n","hey kid you want some candy?\n","put the pedal to the metal, ma!\n"]
@route
def choose_color(state: State, car_color:str):
    """
    Description: Takes the user's body paint color selection and applies it to
    the latest_car in state by calling the color_car function. Once the painted
    car is generated it is displayed along with a message depending on the model.

    Args:
        state (State): current state of the application
        car_color (str): the color selected in the make_model function's
        page, received from the RadioButtonGroup component.

    Returns:
        Page: displays the generated Picture of the car to the user,
        as well as naming and customization options available for the model and
        a message
    """
    state.car_color = car_color
    state.latest_car.color = car_color
    state.drawn_car = color_car(state.latest_car,car_color)
    if state.latest_car.body == CARS["sports"]:
        if state.smess_index <= 4:
            display_mess = sports_messages[state.smess_index]
            state.smess_index += 1
        else:
            state.smess_index = 0
            display_mess = sports_messages[state.smess_index]
        return Page(
            state, [
            change_margin(Div(display_mess),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car")),
            Div(Button("Add a spoiler","add_spoiler"))
            ])
    elif state.latest_car.body == CARS["truck"]:
        if state.tmess_index < 4:
            display_mess = truck_messages[state.tmess_index]
            state.tmess_index += 1
        else:
            state.tmess_index = 0
            display_mess = truck_messages[state.tmess_index]
        return Page(
            state, [
            change_margin(Div(display_mess),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car")),
            Button("IT NEEDS BIGGER WHEELS","get_big_wheels")
            ])
    elif state.latest_car.body == CARS["bus"]:
        if state.bmess_index <= 4:
            display_mess = bus_messages[state.bmess_index]
            state.bmess_index += 1
        else:
            state.bmess_index = 0
            display_mess = bus_messages[state.bmess_index]
        return Page(
            state, [
            change_margin(Div(display_mess),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car")),
            Button("Pick up some kiddos","add_kids")
            ])
    else:
        if state.vmess_index <= 4:
            display_mess = van_messages[state.vmess_index]
            state.vmess_index += 1
        else:
            state.vmess_index = 0
            display_mess = van_messages[state.vmess_index]
        return Page(
            state, [
            change_margin(Div(display_mess),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car")),
            Button("Make it radical","van_decal")
            ])
def color_car(car:Car,car_color:str):
    """
    Description: Called by the choose_color function, takes the latest_car (a Car)
    and turns the Car's body (a string) into a Picture object using list iteration.
    The color of each pixel in the Picture is determined by the characters in the string,
    associated with a color in the pixel_colors dictionary.

    Args:
        car (Car): the latest_car in state, which a Picture of is being created
        car_color (str): the color selected and passed into choose_color, which determines
        what the primary body color of the car is, and gets linked to the "B" keyword
        in the dictionary

    Returns:
        Picture: the generated car picture
    """
    pixel_colors = {
    "B": car_color,
    "W": "lightcyan",
    "T": "black",
    "H": "goldenrod",
    "U": "white",
    "M": "deeppink",
    "Y": "darkkhaki",
    "D": "sienna",
    "S": "royalblue",
    "P": "bisque",
    "F": "orangered",
    "L": "mediumpurple",
    "V": "peru",
    "E": "papayawhip"
    }
    if car.model == "sports":
        car_canvas = Picture.new(600,120)
        scale = 10
        car_width = max(len(row) for row in car.body)
        xoffset = (600 - car_width*scale) // 2
        yoffset = (120 - len(car.body)*scale) // 2
    elif car.model == "truck":
        car_canvas = Picture.new(480,150)
        scale = 8
        car_width = max(len(row) for row in car.body)
        xoffset = (480 - car_width*scale) // 2
        yoffset = (150 - len(car.body)*scale) // 2
    elif car.model == "van":
        car_canvas = Picture.new(700,200)
        scale = 10
        car_width = max(len(row) for row in car.body)
        xoffset = (700 - car_width*scale) // 2
        yoffset = (200 - len(car.body)*scale) // 2
    elif car.model == "bus":
        car_canvas = Picture.new(700,200)
        scale = 7
        car_width = max(len(row) for row in car.body)
        xoffset = (700 - car_width*scale) // 2
        yoffset = (200 - len(car.body)*scale) // 2
    for y, row in enumerate(car.body):
        for x, pixel in enumerate(row):
           for dy in range(scale):
               for dx in range(scale):
                   color = pixel_colors.get(pixel)
                   if color:
                       car_canvas.set_pixel((x*scale+xoffset)+dx,y*scale+yoffset+dy,color)
    return car_canvas
@route
def van_decal(state:State):
    """
    Description: If the user decides to add the optional "make it radical" customization
    to their van, this function changes the latest_car's body string to include a
    decal and regenerates a new Picture the color_car function.

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the updated van Picture with the decal applied and retains
        the option to name the car from the previous page
    """
    state.latest_car.body = CARS["decal_van"].copy()
    state.drawn_car = color_car(state.latest_car, state.latest_car.color)
    return Page(state,[
        change_margin(Div("radical\n"),"12px"),
        state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car"))
        ])
@route
def add_kids(state:State):
    """
    Description:

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the updated school bus Picture with the passengers inside
        and retains the option to name the car from the previous page
    """
    state.latest_car.body = CARS["fullbus"].copy()
    state.drawn_car = color_car(state.latest_car, state.latest_car.color)
    return Page(state,[
        change_margin(Div("captives acquired\n"),"12px"),
        state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car"))
        ])
@route
def add_to_garage(state: State):
    """
    Description:

    Args:
        state (State): current state of the application

    Returns:
        Page: updated home/index page with the new car saved to the garage
    """
    state.garage.append(state.latest_car)
    return index(state)
@route
def name_car(state: State, car_name:str):
    """
    Description:

    Args:
        state (State): current state of the application
        car_name (str): the name given by the user for the new car, passed
        through a TextBox component in a previous page

    Returns:
        Page: a page with a message indicating the successful name change; the
        car is still displayed, along with customization options
    """
    state.latest_car.name = car_name
    if state.latest_car.body == CARS["sports"]:
        return Page(
            state, [
            change_margin(Div("Successfully renamed!\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("Current name: "+state.latest_car.name+"\n",
            TextBox("car_name",state.latest_car.name),
            Button("Change name","name_car"),LineBreak(),
            Button("Add spoiler","add_spoiler"))
            ])
    if state.latest_car.body == CARS["van"]:
        return Page(
            state, [
            change_margin(Div("Successfully renamed!\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("Current name: "+state.latest_car.name+"\n",
            TextBox("car_name",state.latest_car.name),
            Button("Change name","name_car"),LineBreak(),
            Button("Make it radical","van_decal"))
            ])
    if state.latest_car.body == CARS["truck"]:
        return Page(
            state, [
            change_margin(Div("Successfully renamed!\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("Current name: "+state.latest_car.name+"\n",
            TextBox("car_name",state.latest_car.name),
            Button("Change name","name_car"),LineBreak(),
            Button("IT NEEDS BIGGER WHEELS","get_big_wheels"))
            ])
    if state.latest_car.body == CARS["bus"]:
        return Page(
            state, [
            change_margin(Div("Successfully renamed!\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("Current name: "+state.latest_car.name+"\n",
            TextBox("car_name",state.latest_car.name),
            Button("Change name","name_car"),LineBreak(),
            Button("Pick up some kiddos","add_kids"))
            ])
    return Page(
            state, [
            change_margin(Div("Successfully renamed!\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("Current name: "+state.latest_car.name+"\n",
            TextBox("car_name",state.latest_car.name),
            Button("Change name","name_car"))
            ])
@route
def add_spoiler(state:State):
    """
    Description:

    Args:
        state (State): current state of the application

    Returns:
        Page: displays the updated sports car Picture with the spoiler applied and retains
        the option to name the car from the previous page
    """
    if state.latest_car.body == CARS["sports"]:
        for y, row in enumerate(state.latest_car.body):
            spaces = "             "
            if y == 1:
                state.latest_car.body[y]="      BBBBB  "+state.latest_car.body[y]
            elif y == 2:
                state.latest_car.body[y] = "         BBB "+state.latest_car.body[y]
            elif y == 3:
                state.latest_car.body[y] = "          BBB"+state.latest_car.body[y]
            else:
                state.latest_car.body[y] = spaces+state.latest_car.body[y]
    state.drawn_car = color_car(state.latest_car,state.latest_car.color)
    return Page(
            state, [
            change_margin(Div(">:)\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car"))
            ])
@route
def get_big_wheels(state:State):
    """
    Description:

    Args:
        state (State): current state of the application

    Returns: displays the updated truck Picture with bigger wheels and retains
        the option to name the car from the previous page
        
    """
    state.latest_car.body.append("BBBBBBTTTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTTTBBBBBBB")
    state.latest_car.body.append("BBBBBBTTTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTTTBBBBBBB")
    for y, row in enumerate(state.latest_car.body):
        if y==8:
            state.latest_car.body[y] = "BBBBBBBTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTBBBBBBBB"
        elif y==9:
            state.latest_car.body[y] = "BBBBBBTTTTTTTTBBBBBBBBBBBBBBBBBBBBBBBBBTTTTTTTTBBBBBBB"
    swap_ind = -2
    for y, row in enumerate(state.latest_car.body):
        if y>10 and y<13:
            state.latest_car.body[swap_ind],state.latest_car.body[y] = state.latest_car.body[y],state.latest_car.body[swap_ind]
            swap_ind = swap_ind+1
            print(y,row)
        elif y>=13 and y<15:
            state.latest_car.body[y],state.latest_car.body[y+1]=state.latest_car.body[y+1],state.latest_car.body[y]
            print(y,row)
    state.drawn_car = color_car(state.latest_car,state.latest_car.color)
    return Page(
            state, [
            change_margin(Div("yeeeAAAHHhhhHH\n"),"12px"),
            state.drawn_car,
            Div(Button("Save to garage","add_to_garage")),
            Div("You have created: "+state.latest_car.name+"\n",
            "Give it a name",
            TextBox("car_name"),
            Button("Change name","name_car"))
            ])
'''

UNIT TESTING:

'''
# Initial page test
initial_state = State([],None,None,"",0,0,0,0)
expected_page = Page(
    initial_state,
    [
        Header("Shitty Pixel Car Garage"),
        "Choose a shit-box\n",
        Button("Vroom Car", "make_sports"),
        Button("Truk", "make_truck"),
        Button("Mom van", "make_van"),
        Button("SkooBus", "make_bus"),
        Header("Your Garage:"),
        Div("wow such empty")
    ]
)
actual_page = index(initial_state)
assert_equal(actual_page, expected_page)

#choose_color test
color_choice_car = Car(["BHW"],"Red","Test","sports")
color_choice = choose_color(State([],color_choice_car,None,"Test",0,0,0,0), "Red")
assert_equal(color_choice.state.car_color, "Red")

#color_car test
test_car = Car(["BHW"],"Red","Test","sports")
test_picture = color_car(test_car, "Red")
assert_equal(test_picture.get_pixel(285, 55), (255,0,0))

#add_to_garage test
init_state_2 = State([],test_car,test_picture,"Test",0,0,0,0)
expected_state = State([test_car],test_car,test_picture,"Test",0,0,0,0)
assert_equal(add_to_garage(init_state_2),index(expected_state))

#make_sports test
actual_page_sports = make_sports(initial_state)
expected_sports = Car(CARS["sports"].copy(),"","nameless shit-box","sports")
expected_state_sports = State(
    [],
    expected_sports,
    None,
    "",
    0, 0, 0, 0
)
assert_equal(actual_page_sports.state, expected_state_sports)

#make_truck test
actual_page_truck = make_truck(initial_state)
expected_truck = Car(CARS["truck"].copy(),"","nameless shit-box","truck")
expected_state_truck = State(
    [],
    expected_truck,
    None,
    "",
    0, 0, 0, 0
)
assert_equal(actual_page_truck.state, expected_state_truck)

#make_van test
actual_page_van = make_van(initial_state)
expected_van = Car(CARS["van"].copy(),"","nameless shit-box","van")
expected_state_van = State(
    [],
    expected_van,
    None,
    "",
    0, 0, 0, 0
)
assert_equal(actual_page_van.state, expected_state_van)

#make_bus test
actual_page_bus = make_bus(initial_state)
expected_bus = Car(CARS["bus"].copy(),"","detention center transport","bus")
expected_state_bus = State(
    [],
    expected_bus,
    None,
    "",
    0, 0, 0, 0
)
assert_equal(actual_page_bus.state, expected_state_bus)

#add_kids test
no_kids_bus = make_bus(State([],None,None,"Yellow",0,0,0,0)).state.latest_car
with_kids = add_kids(State([],no_kids_bus,color_car(no_kids_bus,"Yellow"),"Yellow",0,0,0,0)).state.latest_car
assert_equal(with_kids.body, CARS["fullbus"])

#add_spoiler test
sample_sports = make_sports(State([],None,None,"Red",0,0,0,0)).state.latest_car
len_ss_row1 = len(sample_sports.body[1])
with_spoiler = add_spoiler(State([],sample_sports,color_car(sample_sports,"Red"),"Red",0,0,0,0)).state.latest_car
assert_equal(len(with_spoiler.body[1]), len_ss_row1+13)

#get_big_wheels test
test_truck = Car(CARS["truck"].copy(), "Green", "Test Truck", "truck")
original_truck_len = len(test_truck.body)
truck_picture = color_car(test_truck, "Green")
state_with_test_truck = State([test_truck],test_truck,truck_picture, "Green",0,0,0,1)
actual_page_bigwheels = get_big_wheels(state_with_test_truck)
assert_equal(len(actual_page_bigwheels.state.latest_car.body), original_truck_len+2)

#van_decal test
pre_decal_state = make_van(initial_state).state
decal_appld_page = van_decal(pre_decal_state)
assert_equal(decal_appld_page.state.latest_car.body, CARS["decal_van"])

#name_car test
named_truck_update = name_car(state_with_test_truck,"bingus")
assert_equal(named_truck_update.state.latest_car.name,"bingus")

start_server(State([],None,None,"",0,0,0,0))

