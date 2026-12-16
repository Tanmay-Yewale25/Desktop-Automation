import threading

import pyautogui
from pynput import keyboard
import flet as ft
import json
from recognition_by_vosk import speech_to_text
import asyncio
def main(page : ft.Page):
    
   
    
    pos_list = []
    textbox = ft.TextField(label="Enter the name of Automation" , width=page.width * 0.65 , height=50 , border_color="#2225EE" , 
                           border_radius=10 , focused_border_color="#EE22E0" ,  opacity=1 ,
                           color="Black", 
                           on_submit=lambda e : add_automation(e.control.value) , hint_text= "Enter the name of Automation",
                           )
    button = ft.Button("Add Automation" , width=page.width * 0.25 , height=50 , bgcolor="#22D3EE" , color="#0B1020" , on_click=lambda e : add_automation(textbox.value))
    def on_enter(key):
        
        pos_list.append(pyautogui.position())
        
    premium = True     # premium
            
    page.bgcolor =  "#0B1020" 
      
    row = ft.Row(controls=[textbox , button])
    col = ft.Column(spacing=20,
                controls=[row ,ft.Row(controls = [] , spacing = 20),ft.Row(controls = [] , spacing = 20)] 
            )
    
    
    
    page.padding = 20
    title = ft.Text("Automate Desktop" , size=30 , weight="Bold" , color="#082F49" , text_align="center" , font_family="Century")
    page.appbar = ft.AppBar(title = title , bgcolor="#22D3EE" , opacity=0.8  , center_title=True,
                            )
    
    main_container = ft.Container(padding=30,height=650 , width=float("inf") , bgcolor="#D2F6F9" , opacity=1 , margin=ft.Margin.only(top=20) , blur=10 , border_radius=20,
            content=col)
    
    page.add(main_container)
    
    def add_automation(title):
        
        
        
        
        if(not(premium)):
            condition = len(col.controls[1].controls) == 0 and len(title.strip()) > 0
            
        else:
            condition=(len((col.controls[1].controls)) + len((col.controls[2].controls))) <= 4 and len(title.strip()) > 0
        
        
        if(condition):
            text = ft.Text(f"{title}",size=20 , weight="Bold" , color="#D0E4F1" , text_align="center" , font_family="Century")
            edit_btn = ft.IconButton(icon=ft.Icons.EDIT, tooltip="Edit Automation", 
                                        on_click= lambda e : make_automation(e , title))
            
            run_btn = ft.IconButton(icon=ft.Icons.PLAY_ARROW, 
                                    tooltip="Run Automation", 
                                    margin=ft.Margin.only(right=40),
                                    on_click= lambda e : automate( title))
            
            a_container = ft.Container(
                height=100 ,
                width = page.width * 0.3,
                bgcolor="#0B1020" ,
                border_radius=10,
                padding=10,
                content=ft.Column(horizontal_alignment = ft.MainAxisAlignment.END,
                    controls=[ft.Row(
                        controls=[text ,ft.Container(expand=True),ft.Row(alignment=ft.MainAxisAlignment.END ,
                                                    controls = [ft.IconButton(icon=ft.Icons.DELETE, alignment = ft.Alignment.CENTER_RIGHT,
                                                                              tooltip="Delete Automation", 
                                                                on_click=lambda e : remove_automation(a_container , text))])]) , 
                              
                              ft.Row(alignment=ft.MainAxisAlignment.END ,controls=[run_btn , edit_btn])]
                )
            )
            
            
            if(premium):
            
                if(len(col.controls[1].controls) < 3):
                    col.controls[1].controls.append(a_container)
                    
                else:
                    col.controls[2].controls.append(a_container)
                    
            else:
                if((len(col.controls[1].controls) + len(col.controls[2].controls) )== 0):
                    col.controls[1].controls.append(a_container)
            
            with open("automation.json", "r") as f:
                data = json.load(f)
                    
            task = {
                    "name" : title,
                    "task_num" : len(data)+1
                }
                  
            print(type(data))
            
            if(not(premium)):
                condition_enter = len(data) == 0
                
            else:
                condition_enter = len(data) <= 4
            
            
            if(condition_enter):
                if(len(data) == 0):
                    add_in_file = True
                
                for item in data:
                    if(item["name"] != task["name"]):
                        add_in_file = True
                        
                    
                    else : 
                        add_in_file = False
                        break
                    
                if(add_in_file):
                    data.append(task)
                    
                    
                        
                            
                    
            with open("automation.json", "w") as file:
                json.dump(data, file , indent=4)
                        
            textbox.value = ""
            
        elif(len(title.strip()) == 0):
            dialog = ft.AlertDialog(
                            title = ft.Text("Please Enter Name of Automation Preset." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                        )
            page.show_dialog(dialog)
            dialog.open = True
            
        else:
            
            if(premium):
                dialog = ft.AlertDialog(
                                title = ft.Text("Maximum Limit Reached." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                            )
                page.show_dialog(dialog)
                dialog.open = True
            
            else:  
                dialog = ft.AlertDialog(
                    title = ft.Text("Free Tier has limited Automation preset making.\nUpgrade to Premium for exciting functions." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                )
                page.show_dialog(dialog)
                dialog.open = True
            
        
        page.update()
     
    with open("automation.json" , "r") as f2:
        p_data = json.load(f2)
            
    for item in p_data:
        if(not(premium)):
            cond = item["task_num"] <= 1
            
        else:
            cond = item["task_num"] <= 5
            
        if(cond):
            add_automation(item["name"])
        
    def remove_automation(control , text):
        
        
        if(control in col.controls[1].controls):
            col.controls[1].controls.remove(control)
            
        elif(control in col.controls[2].controls):
            col.controls[2].controls.remove(control)
            
        page.update()
        
        with open("automation.json" , "r") as delete:
            d_data = json.load(delete)
            
        for item in d_data:
            if(item["name"] == text.value):
                d_data.remove(item)
                break
            
        with open("automation.json", "w") as file:
            json.dump(d_data, file , indent=4)
            
            
            
    
    
        
         
    
    
    page.remove(main_container)
    
    main_container.content = col 
    
    
    
    page.add(main_container)
    page.update()
    
    
    def make_automation(e , title):
        page.clean()
        
        
        with open("automation.json" , "r") as file:
            paras = json.load(file)
          
        t_time = 1
        t_iteration = 1  
        for task in paras:
            if(task["name"] == title):
                if("time" in task and "iteration" in task):
                    t_time = task["time"]
                    t_iteration = task["iteration"]
                    break
        automation_list = ft.ListView(controls = [ft.Text("Automation Actions" , align = ft.Alignment.CENTER , size=25 , color="Black") , ] , spacing=20)
        automation_list_box = ft.Container(height=500 , width=(page.width * 0.45) , bgcolor="#979797B3",border_radius=20,
                                                   margin=ft.Margin.only(top=30) , content=automation_list , padding=20)
        
        
        option_box_grid = ft.Column(controls = [ft.Text("title" ) , ] )
        option_box = ft.Container(height=500 , width= (page.width * 0.45), bgcolor="#979797B3" ,opacity=0 ,
                                   content= option_box_grid , alignment = ft.Alignment.CENTER , padding = 20 ,
                                   border_radius=20 , animate=ft.Animation(duration = 1500,curve =  ft.AnimationCurve.EASE_IN_OUT)
                                   )
        
        
        click_btn = ft.Button("Click" , tooltip="Click Action" , on_click=lambda e : add_option_box(option_box, option_box_grid ,automation_list, e , title))
        move_btn = ft.Button("Move" , tooltip="Move Action" , on_click=lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        copy_btn = ft.Button("Copy" , tooltip="Copy (ctrl + c)" , on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        right_click_btn = ft.Button("Right Click" , tooltip="Right Click" , on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        paste_btn = ft.Button("Paste" , tooltip="Paste (ctrl + v)" , on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        
        type_btn =  ft.Button("Type" , tooltip="Type any Phrase,  [Get Premium to unlock]" , disabled = True ,
                              on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        
        enter_btn = ft.Button("Enter" , tooltip="Enter Button" , disabled = False ,
                              on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
        
        increment_click_btn = ft.Button("Increment Click" , tooltip="Increment Click [Upgrade to premium for Unlock]" , disabled = True ,
                            on_click = lambda e : add_option_box(option_box, option_box_grid, automation_list, e , title))
                
        
        
        
        if(premium):
            type_btn.disabled = False
            type_btn.tooltip = "Type any phrase."
        
                  
        if(premium):
            increment_click_btn.disabled = False
            increment_click_btn.tooltip = "Increment Click" 
                      
                             
        automation_run_num = ft.TextField(hint_text="Iterations" , label="Iterations",
                                          keyboard_type=ft.KeyboardType.NUMBER , width=150,
                                          input_filter=ft.NumbersOnlyInputFilter() ,
                                          color="Black",
                                          border_color="#E8E8E8",
                                          focused_border_color="White",
                                          
                                          value=t_iteration,
                                          on_submit= lambda e : store_iteration(int(e.control.value) , title)) 
        
        class DecimalFilter(ft.InputFilter):
            def __init__(self):
                super().__init__(
                    regex_string=r"^\d*\.?\d*$",
                    replacement_string=""
                )
        automation_time = ft.TextField(hint_text="Time per Action" , label = "Time per Action",
                    
                                                  keyboard_type=ft.KeyboardType.NUMBER , width=150,
                                                  input_filter=DecimalFilter(),
                                                  border_color="#E8E6E6",
                                                  focused_border_color="White",
                                                  color="Black",
                                                  value= t_time,
                                                  on_submit= lambda e : store_time(float(e.control.value) , title)) 
        
        run_btn = ft.IconButton(icon=ft.Icons.PLAY_ARROW , tooltip="Run Automation",
                                height = 50,
                                width = 50,icon_size= 40,
                                icon_color= "black",
                                margin=ft.Margin.only(left=50),
                                on_click= lambda e : automate(title))
        
        main_box_part = ft.Row(controls=[
            ft.Row(controls = [
                ft.Column(controls=[ ft.Row(controls = [ft.Column(controls = [ft.Row( controls = [click_btn , move_btn , copy_btn , right_click_btn , paste_btn , type_btn ] ) , 
                                                                              ft.Row(controls = [enter_btn, increment_click_btn])])    ]) , automation_list_box])]), 
            ft.Row(controls=[ft.Column(controls = [ft.Row(controls = [automation_run_num , automation_time , run_btn]) , option_box])])] , alignment=ft.MainAxisAlignment.SPACE_BETWEEN , 
                                )
            
            
        main_box = ft.Container(
                height=650 ,
                width=float("inf"),
                bgcolor="#D1D1D1FF",
                border_radius=20,
                padding=30,
                margin=30,
                content=main_box_part
            )
            
            
            
        page.add(
                main_box
            )
        
        with open("automation.json" , "r") as list_action:
            actions = json.load(list_action)
            
        for item in actions:
            
            if(item["name"] == title):
                keys_list = []
                for keys in item:
                    keys_list.append(keys)
                    
                for i in range(len(keys_list)):
                    if(i >= 2):
                        if(keys_list[i] != "time" and keys_list[i] != "iteration"):
                            if(len([item[keys_list[i]]]) == 1):
                                save_previous_action_list(keys_list[i] ,automation_list , item[keys_list[i]][0] )
                                
                            elif(len([item[keys_list[i]]]) == 2):
                                print( item[keys_list[i]][1])
                                save_previous_action_list(keys_list[i] ,automation_list , item[keys_list[i]][0] , item[keys_list[i]][1])
                    
        page.update()
            
    def add_option_box(option_box , option_box_grid ,automation_list ,  e , title):
            
            
        option_box.opacity = 1
        
        option_box_grid.controls.clear()
        
        with open("automation.json" , "r") as file:
            data = json.load(file)
            
        action = e.control.content.lower()
        print(action)
        
        title_text = ft.Text("Position Recording Pannel" , font_family="Century" , size=30 , color="#110202" )
        option_box_grid.controls.append(title_text)
        if(action == "click"):
            reading = ft.Text("test" , font_family="Century" , size=23 , color="#414141")
            pos = ft.Button("Record Click position" , margin = ft.Margin.only(top=50) , on_click = lambda e : page.run_task(record_pos , action , title , reading))
            
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click= lambda e : save_action_list(e , action , automation_list , reading))
            
            option_box_grid.controls.append(pos)
            option_box_grid.controls.append(reading)
            option_box_grid.controls.append(save_btn)
            
            page.update()
            
            # options_box.content
            
                    
        elif(action == "move"):
            reading = ft.Text("test" , font_family="Century" , size=23 , color="#060606")
            move_pos = ft.Button("Record Movement position" , margin=ft.Margin.only(top=50) , on_click = lambda e : page.run_task(record_pos , action , title , reading))
            
            
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click=lambda e : save_action_list(e , action , automation_list , reading))
            
            option_box_grid.controls.append(move_pos)
            option_box_grid.controls.append(reading)
            option_box_grid.controls.append(save_btn)
            
            
                    
        elif(action == "copy"):
            pos_1_text = ft.Text("Test Reading" , size=15 )
            pos_1_btn = ft.Button("Record Starting Position" , margin = ft.Margin.only(top=100 , right=50),
                                  on_click=lambda e :page.run_task(record_pos , action , title , pos_1_text))
            
            pos_2_text = ft.Text("Test Reading" , size=15 )
            pos_2_btn = ft.Button("Record Ending Position" , margin = ft.Margin.only(top=100),
                                  on_click=lambda e : page.run_task(record_pos , action , title , pos_2_text))
            
            save = ft.Button("Save" , margin = ft.Margin.only(top=100 , left=-50),
                             on_click=lambda e : save_action_list(e, action , automation_list , pos_1_text,pos_2_text))
    
            partition = ft.Row(controls=[ft.Column(controls=[pos_1_btn , pos_1_text , ft.Button("a " , margin = ft.Margin.only(top=100) , opacity=0)]) ,
                                         ft.Column(controls=[pos_2_btn , pos_2_text , save])])
            option_box_grid.controls.append(partition)
            
        elif(action == "right click"):
            reading = ft.Text("test" , font_family="Century" , size=23 , color="#000000")
            pos = ft.Button("Record Click position" , margin = ft.Margin.only(top=50) , on_click = lambda e : page.run_task(record_pos , action , title , reading))
            
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click= lambda e : save_action_list( e , action , automation_list , reading))
                    
            option_box_grid.controls.append(pos)
            option_box_grid.controls.append(reading)
            option_box_grid.controls.append(save_btn)
            
            page.update()
        
            
        
    
            
            
        elif(action == "paste"):
            reading = ft.Text("test" , font_family="Century" , size=23 , color="#000000")
            pos = ft.Button("Position Paste Text" , margin = ft.Margin.only(top=50) , on_click = lambda e : page.run_task(record_pos , action , title , reading))
            
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click= lambda e : save_action_list(e , action , automation_list , reading))
                            
            option_box_grid.controls.append(pos)
            option_box_grid.controls.append(reading)
            option_box_grid.controls.append(save_btn)
                    
            page.update()
            
            
        elif(action == "type"):
            reading = ft.Text("test" , font_family="Century" , size=23 , color="#000000")
            type_text = ft.TextField(label = "Enter phrase to be Typed." ,color="Black",
                                     border_color="#B8B6B6",
                                     focused_border_color="White",
                                     
                                     margin=ft.Margin.only(top=50) , on_submit=lambda e : record_typing(e , title , reading))
                    
                    
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click=lambda e : save_action_list(e , action , automation_list , reading))
                    
            option_box_grid.controls.append(type_text)
            option_box_grid.controls.append(reading)
            option_box_grid.controls.append(save_btn)
            
            
        elif(action == "enter"):
            type_text = ft.Button("Record Enter Action." , margin=ft.Margin.only(top=50) , on_click=lambda e : record_enter(e , title))
                         
            save_btn = ft.Button("Save" , margin = ft.Margin.only(top=200) , on_click=lambda e : save_action_list(e , action , automation_list))
                              
            option_box_grid.controls.append(type_text)
                        
            option_box_grid.controls.append(save_btn)
            
        elif(action == "increment click"):
            pos_1_text = ft.Text("Test Reading" , size=15 )
            pos_1_btn = ft.Button("Record First Position" , margin = ft.Margin.only(top=100 , right=50),
                                          on_click=lambda e :page.run_task(record_pos , action , title , pos_1_text))
                    
            pos_2_text = ft.Text("Test Reading" , size=15 )
            pos_2_btn = ft.Button("Record Second Position" , margin = ft.Margin.only(top=100),
                                          on_click=lambda e : page.run_task(record_pos , action , title , pos_2_text))
            
            instruction = ft.Text(" Instruction : It record perpendicular distance, between two clicks.\n              This distance is maintained between each click.",
                                  margin=ft.Margin.only(top=20) , size=16)       
            save = ft.Button("Save" , margin = ft.Margin.only(top=120 , left=-50),
                                     on_click=lambda e : save_action_list(e, action , automation_list , pos_1_text,pos_2_text))
            
            partition = ft.Column(controls= [ft.Row(controls=[ft.Column(controls=[pos_1_btn , pos_1_text ,ft.Button("a" , margin=ft.Margin.only(top=116) , opacity=0)]) ,
                                         
                                                 ft.Column(controls=[pos_2_btn , pos_2_text , save])]),
                                             ft.Row(controls=[instruction])])
            option_box_grid.controls.append(partition)
            
            
        page.update()
        
            
                    
        
            
    def save_action_list(e , action , automation_list , reading= ft.Text("--"), second="--"):
        e.control.disabled = True
        if(reading is not None):
                
            if("Test Reading" != reading.value or "test" != reading.value):
                if(action == "click"):
                    
                    text = f"{len(automation_list.controls)}. Click at {reading.value}"
                    
                    
                    tile = ft.ListTile(leading=ft.Text(text, size=15, color="Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "move"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Move at {reading.value}" , size=15, color="Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 , width=200)
                    automation_list.controls.append(tile)
                    
                elif(action == "right click"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Right Click at {reading.value}" , size=15, color="Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                            
                elif(action == "copy"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Copy from {reading.value} to {second.value}" , size=15 , color="Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "paste"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Paste at {reading.value}" , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "type"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Type \"{reading.value}\"" , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "enter"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Enter " , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "increment click"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Increment Click " , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                else:
                    dialog = ft.AlertDialog(
                                            title = ft.Text("Give Position First." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                        )
                    page.show_dialog(dialog)
                    dialog.open = True
                
        else:
            dialog = ft.AlertDialog(
                            title = ft.Text("Give Position First." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                        )
            page.show_dialog(dialog)
            dialog.open = True
            
            
    def save_previous_action_list(action , automation_list , reading = "--", second="--"):
            
        if(reading is not None):
                    
            if("Test Reading" != reading or "test" != reading):
                if(action == "click" or action[0:len(action)-1] == "click" or action[0:len(action)-2] == "click"):
                        
                    text = f"{len(automation_list.controls)}. Click at  X = {reading[0]} , Y = {reading[1]}"
                        
                        
                    tile = ft.ListTile(leading=ft.Text(text, size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) ,
                                       bgcolor="white" , max_width=300   )
                    automation_list.controls.append(tile)
                        
                elif(action == "move" or action[0:len(action)-1] == "move" or action[0:len(action)-2] == "move"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Move at  X = {reading[0]} , Y = {reading[1]}" , size=15, color = "Black") , 
                                       shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 , width=200 
                                       )
                    automation_list.controls.append(tile)
                        
                elif(action == "right click" or action[0:len(action)-1] == "right click" or action[0:len(action)-2] == "right click"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Right Click at X = {reading[0]} , Y = {reading[1]}" , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                                
                elif(action == "copy" or action[0:len(action)-1] == "copy" or action[0:len(action)-2] == "copy"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Copy from X = {reading[0]} , Y = {reading[1]} " , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                        
                elif(action == "paste" or action[0:len(action)-1] == "paste" or action[0:len(action)-2] == "paste"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Paste at X = {reading[0]} , Y={reading[1]}" , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "type" or action[0:len(action)-1] == "type" or action[0:len(action)-2] == "type"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Type \" {reading} \"" , size=15, color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "enter" or action[0:len(action)-1] == "enter" or action[0:len(action)-2] == "enter"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Enter" , size=15 , color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
                elif(action == "increment click" or action[0:len(action)-1] == "increment click" or action[0:len(action)-2] == "increment click"):
                    tile = ft.ListTile(leading=ft.Text(f"{len(automation_list.controls)}. Increment Click" , size=15 , color = "Black") , shape=ft.RoundedRectangleBorder(radius=10) , bgcolor="white" , max_width=300 )
                    automation_list.controls.append(tile)
                    
    def delete_action(action , title , list , tile):
        
        list.controls.remove(tile)
        page.update()
        
        with open("automation.json" , "r") as delete:
            d = json.load(delete)
            
        for item in d:
            if(item["title"] == title):
                count = 0
                for keys in item:
                    if(keys == action or keys[0:(len(keys)-1)] == action or keys[0:(len(keys)-2)] == action):
                        count += 1
                        
                if(count != 0):
                    del item[f"{action.lower()}{count}"]
                
                else:
                    del item[f"{action.lower()}"]    
                    
        with open("automation.json" , "w") as new:
            json.dump(d , new , indent=4)                
            
    async def record_pos(action , title , reading):
        
        with open("automation.json" , "r") as file:
            data = json.load(file)
            
        
        
        transcript = await asyncio.to_thread(
            speech_to_text,
            timeout=10
        )
        
            
        if not transcript:
            dialog = ft.AlertDialog(
                title = ft.Text("No speech detected. Please try again." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
            )
            page.show_dialog(dialog)
            dialog.open = True
            
        elif("record" in transcript.lower() or "recorded" in transcript.lower()):
            if(action.lower() == "click"):
                    
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if (keys == "click" or keys[0:(len(keys)-1)] == "click" or keys[0:(len(keys)-2)] == "click"):
                                count += 1
                                            
                        if(count != 0):
                            
                            n_key = f"click{count}"
                                                
                            item[n_key] = [tuple(pyautogui.position() ,)]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                            title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                        )
                            page.show_dialog(dialog)
                            dialog.open = True
                            
                        else:
                            item[action.lower()] = [tuple(pyautogui.position() ,)]
                            reading.value = pyautogui.position()
                            
                            dialog = ft.AlertDialog(
                                                    title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                    )
                            page.show_dialog(dialog)
                            dialog.open = True
                            
            elif(action.lower() == "right click"):
                
                                    
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if (keys == "right click" or keys[0:(len(keys)-1)] == "right click" or keys[0:(len(keys)-2)] == "right click"):
                                count += 1
                                                            
                        if(count != 0):
                                            
                            n_key = f"right click{count}"
                                                                
                            item[n_key] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            
                            dialog = ft.AlertDialog(
                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                    )
                            page.show_dialog(dialog)
                            dialog.open = True
                            
                            
                        else:
                            item[action.lower()] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            
                            dialog = ft.AlertDialog(
                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                )
                            page.show_dialog(dialog)
                            dialog.open = True
                        
                
          
            elif(action.lower() == "move"):
                
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if (keys == "move" or keys[0:(len(keys)-1)] == "move" or keys[0:(len(keys)-2)] == "move"):
                                count += 1
                                                        
                        if(count != 0):
                            
                            n_key = f"move{count}"
                                                                
                            item[n_key] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            
                            dialog = ft.AlertDialog(
                                            title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                        )
                            page.show_dialog(dialog)
                            dialog.open = True
                            
                        else:
                            item[action.lower()] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            
                            dialog = ft.AlertDialog(
                                                    title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                    )
                            page.show_dialog(dialog)
                            dialog.open = True
                        
                        
            elif(action.lower() == "copy"):
                
                
                #appending mechanism
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if(keys == "copy" or keys[0:(len(keys)-1)] == "copy" or keys[0:(len(keys)-2)] == "copy"):
                                count += 1
                            
                        for keys2 in item:
                            if(keys2 == "copy" or keys2[0:(len(keys2)-1)] == "copy" or keys2[0:(len(keys2)-2)] == "copy"):
                                if(item[keys2] != None):
                                    if(len(item[keys2]) == 1):
                                        pos = tuple(pyautogui.position() , )
                                        item[keys2].append(pos)
                                        reading.value = pyautogui.position()
                                        
                                        dialog = ft.AlertDialog(
                                                                                            title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                            )
                                        page.show_dialog(dialog)
                                        dialog.open = True
                                        
                                        page.update()
                                        with open("automation.json" , "w") as pos_update:
                                            json.dump(data, pos_update , indent=4)
                                        return 0
                                
                        if(count != 0):
                            n_key = f"copy{count}"
                            item[n_key] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                    )
                            page.show_dialog(dialog)
                            dialog.open = True
                                
                        else:
                            item[action.lower()] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                    title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                    )
                            page.show_dialog(dialog)
                            dialog.open = True
                       
                       
            elif(action.lower() == "increment click"):
                            
                            
                #appending mechanism
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if(keys == "increment click" or keys[0:(len(keys)-1)] == "increment click" or keys[0:(len(keys)-2)] == "increment click"):
                                count += 1
                                        
                        for keys2 in item:
                            if(keys2 == "increment click" or keys2[0:(len(keys2)-1)] == "increment click" or keys2[0:(len(keys2)-2)] == "increment click"):
                                if(item[keys2] != None):
                                    if(len(item[keys2]) == 1):
                                        pos = tuple(pyautogui.position() , )
                                        item[keys2].append(pos)
                                        reading.value = pyautogui.position()
                                                    
                                        dialog = ft.AlertDialog(
                                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                )
                                        page.show_dialog(dialog)
                                        dialog.open = True
                                                    
                                        page.update()
                                        with open("automation.json" , "w") as pos_update:
                                            json.dump(data, pos_update , indent=4)
                                        return 0
                                            
                        if(count != 0):
                            n_key = f"increment click{count}"
                            item[n_key] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                                )
                            page.show_dialog(dialog)
                            dialog.open = True
                                            
                        else:
                            item["increment click"] = [tuple(pyautogui.position() , )]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                                )
                            page.show_dialog(dialog)
                            dialog.open = True
                                                    
                                        
                                
                                
                                
                                    
                    
                            
                        
                            
            elif(action.lower() == "paste"):
                for item in data:
                    if(item["name"] == title):
                        count = 0
                        for keys in item:
                            if (keys == "paste" or keys[0:(len(keys)-1)] == "paste" or keys[0:(len(keys)-2)] == "paste"):
                                count += 1
                                                                                        
                        if(count != 0):
                                                            
                            n_key = f"paste{count}"
                                                                                                
                            item[n_key] = [tuple(pyautogui.position(),)]
                            reading.value = pyautogui.position() 
                            dialog = ft.AlertDialog(
                                                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                )
                            page.show_dialog(dialog)
                            dialog.open = True  
                            
                        else:
                            item[action.lower()] = [tuple(pyautogui.position(),)]
                            reading.value = pyautogui.position()
                            dialog = ft.AlertDialog(
                                                                                title = ft.Text("Position Recorded." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                )
                            page.show_dialog(dialog)
                            dialog.open = True
                            
                        
            
            page.update()
            with open("automation.json" , "w") as pos_update:
                json.dump(data, pos_update , indent=4)
                
    def store_time(time=0.5 , auto_name=" "):
        with open("automation.json" , "r") as file:
            insert_time = json.load(file)
            
        if(time <= 5):
            
            for item in insert_time:
                if(item["name"] == auto_name):
                    item["time"] = time
                    
        else : 
            dialog = ft.AlertDialog(
                                    title = ft.Text("Warning. \nMaximum 5 seconds are allowed. More time will harm your PC." , 
                                    size=20 , weight="Bold" , color="#FD0303" , text_align="center" , font_family="Century",),
                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                    )
            page.show_dialog(dialog)
            dialog.open = True
                
        with open("automation.json" , "w") as new_file:
            json.dump(insert_time , new_file , indent=4)
            
    def store_iteration(iteration = 1 , auto_name = " "):
        with open("automation.json" , "r") as file:
            insert_iteration = json.load(file)
            
        
        if(iteration <= 20):
                      
            for item in insert_iteration:
                if(item["name"] == auto_name):
                    item["iteration"] = iteration
                    
        else :
            dialog = ft.AlertDialog(
                                    title = ft.Text("Warning. \nMaximum 20 iterations are allowed. More iterations will harm your PC." ,
                                                    size=20 , weight="Bold" , color="#FD0303" , text_align="center" , font_family="Century",),
                                    actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                    )
            page.show_dialog(dialog)
            dialog.open = True
                    
        with open("automation.json" , "w") as new_file:
            json.dump(insert_iteration , new_file , indent=4)
                
    
    #Automation Mechanism
    stop_event = threading.Event()
    def automate(title):
        with open("automation.json" , "r") as automation:
            a_data = json.load(automation)
            
        for item in a_data:
            if(item["name"] == title):
                
                if("iteration" in item):
                    iterate = item["iteration"]
                    
                else:
                    iterate = 1
                    
                #iteration remaining
                
                for j in range(iterate):
                    key_list = []
                    for keys in item:
                        key_list.append(keys)
                    
                    
                       
                    for i in range(len(key_list)):
                        if(i >= 2):
                            if("time" in key_list):
                                time = item["time"]
                            elif("time" not in key_list):
                                time = 1
                            if(key_list[i]!="time" and key_list[i] != "iteration"):
                                
                                if (stop_event.is_set()):
                                    print("Automation stopped.")
                                    
                                    exit()
                                
                                
                                elif(key_list[i] == "click" or key_list[i][0:len(key_list[i])-1] == "click" or key_list[i][0:len(key_list[i])-2] == "click"):
                                    pyautogui.click(*item[key_list[i]] , duration=time)
                                    
                                elif(key_list[i] == "move" or key_list[i][0:len(key_list[i])-1] == "move" or key_list[i][0:len(key_list[i])-2] == "move"):
                                    
                                    pyautogui.moveTo(*item[key_list[i]] , duration=time)
                                    
                                elif(key_list[i] == "paste" or key_list[i][0:len(key_list[i])-1] == "paste" or key_list[i][0:len(key_list[i])-2] == "paste"):
                                    pyautogui.click(*item[key_list[i]] , duration=time)
                                    pyautogui.hotkey("ctrl" , "v")
                                    
                                elif(key_list[i] == "copy" or key_list[i][0:len(key_list[i])-1] == "copy" or key_list[i][0:len(key_list[i])-2] == "copy"):
                                    pyautogui.moveTo(*item[key_list[i]][0] , duration=time)
                                    pyautogui.dragTo(*item[key_list[i]][1] , duration=time)
                                    pyautogui.hotkey("ctrl" , "c")
                                    
                                elif(key_list[i] == "right click" or key_list[i][0:len(key_list[i])-1] == "right click" or key_list[i][0:len(key_list[i])-2] == "right click"):
                                    pyautogui.rightClick(*item[key_list[i]] , duration=time)
                                    
                                elif(key_list[i] == "type" or key_list[i][0:len(key_list[i])-1] == "type" or key_list[i][0:len(key_list[i])-2] == "type"):
                                    pyautogui.write(str(item[key_list[i]][0]) , interval=(time/(len(str(item[key_list[i]]))*2)))
                                    
                                elif(key_list[i] == "enter" or key_list[i][0:len(key_list[i])-1] == "enter" or key_list[i][0:len(key_list[i])-2] == "enter"):
                                    pyautogui.press("enter")
                                    
                                elif(key_list[i] == "increment click" or key_list[i][0:len(key_list[i])-1] == "increment click" or key_list[i][0:len(key_list[i])-2] == "increment click"):
                                    
                                         
                                        
                                    if(j == 0):
                                        pyautogui.click(*item[key_list[i]][0] , duration=time)
                                        p1 = item[key_list[i]][0]
                                        p2 = item[key_list[i]][1]
                                        diffx = max(p1[0] , p2[0]) - min(p1[0] , p2[0])
                                        diffy = max(p1[1] , p2[1]) - min(p1[1] , p2[1])
                                        
                                        if(diffx > diffy):
                                            item[key_list[i]].append("x")
                                            
                                        elif(diffx < diffy):
                                            item[key_list[i]].append("y")
                                        
                                        
                                    else:
                                        
                                        p1 = item[key_list[i]][0]
                                        p2 = item[key_list[i]][1]
                                        diffx = max(p1[0] , p2[0]) - min(p1[0] , p2[0])
                                        diffy = max(p1[1] , p2[1]) - min(p1[1] , p2[1])
                                        if(item[key_list[i]][2] == "x"):
                                            click = item[key_list[i]][0]
                                            n_click = [(click[0]+(diffx*(j))), click[1]]
                                            pyautogui.click(*n_click , duration=time)
                                            
                                        elif(item[key_list[i]][2] == "y"):
                                            click = item[key_list[i]][0]
                                            n_click = [click[0], (click[1]+(diffy*(j)))]
                                            pyautogui.click(*n_click , duration=time)
                                            
                                            
        with open("automation.json" , "w") as axis:
            json.dump(a_data , axis , indent=4)
                                        
                                                                    
                                
                                                                    
                                    
    
    def on_keyboard(e: ft.KeyboardEvent):
        if e.key == "Escape":
            stop_event.set()
            print("Stopping automation...")   
                                        
    async def run_function(e):
        stop_event.clear()
        await asyncio.to_thread(automate)
        
        
    def record_typing(input , title , reading) :
        reading.value = input.control.value
        page.update()
        with open("automation.json" , "r") as s_type:
            store = json.load(s_type)
            
        
        for item in store:
            if(item["name"] == title):
                count = 0
                    
                for keys in item.keys():
                    
                    if(keys == "type" or keys[0:(len(keys)-1)] == "type" or keys[0:(len(keys)-2)] == "type"):
                        count += 1
                        
                if(count != 0):
                    id = f"type{count}"
                    item[id] = [input.control.value]
                    dialog = ft.AlertDialog(
                                            title = ft.Text("Phrase Saved." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                                actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                             )
                    page.show_dialog(dialog)
                    dialog.open = True
                    
                    
                    
                else:
                    item["type"] = [input.control.value]
                    dialog = ft.AlertDialog(
                                        title = ft.Text("Phrase Saved." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                        actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                                                                                 )
                    page.show_dialog(dialog)
                    dialog.open = True
                    
                    
                    
            
        
        
        with open("automation.json" , "w") as typing:
            json.dump(store , typing , indent=4)
            
            
    def record_enter(e , title):
        
        with open("automation.json" , "r") as enter:
            info = json.load(enter)
            
        for item in info :
            if(item["name"] == title):
                count = 0
                for keys in item.keys():
                                    
                    if(keys == "type" or keys[0:(len(keys)-1)] == "type" or keys[0:(len(keys)-2)] == "type"):
                        count += 1
                        

                if(count != 0):
                    item[f"enter{count}"] = "Enter"
                    dialog = ft.AlertDialog(
                                        title = ft.Text("Enter Action Saved." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                        actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                        )
                    page.show_dialog(dialog)
                    dialog.open = True
                else:
                    item["enter"] = "Enter"
                    dialog = ft.AlertDialog(
                                            title = ft.Text("Enter Action Saved." , size=20 , weight="Bold" , color="#0B1020" , text_align="center" , font_family="Century",),
                                            actions=[ft.TextButton("Close" , on_click=lambda e : page.pop_dialog() )],
                                            )
                    page.show_dialog(dialog)
                    dialog.open = True
                    
                    
        with open("automation.json" , "w") as n :
            json.dump(info , n , indent=4)
            
    
                
            
            
            
            
    
    
    
ft.run(main)