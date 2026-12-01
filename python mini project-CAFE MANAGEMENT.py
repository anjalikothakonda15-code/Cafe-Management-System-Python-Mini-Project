#python Mini project-CAFE MANAGEMENT
#step1:Greetings to the user
#step 2: display all menu items{'salad':50,'Burger':100,'Chicken loli pop':130,'manchurya':70,'pop corn':80}
#step 3:note the Item
#step 4:check item in our menu
#            if yes:add the cost
#                     ask user for anything else
#            if yes:note the second item
#                  check item  in our menu
#                     calculate both items and display
#            if no:ENd order & Display
#            if no:Display error msg
menu={'salad':50,'Burger':100,'Chicken loli pop':130,'manchurya':70,'pop corn':80}
print('Welcome to our Coder Cafe')
print('salad:50\nBurger:100\nChicken loli pop:130\nmanchurya:70\npop corn:80')
order_item=input('Enter your Item:')
order_total=0
if order_item in menu:
    order_total+= menu[order_item]
    order=input('Do you want anything else(yes/No):')
    if order=='yes':
        order_item2=input('enter your second item:')
        if order_item2 in menu:
            order_total+=menu[order_item2]
            print(f'your order value:{order_total}')
    else:
        print(f'your order value:{order_total}')
else:
    print('your enterd a wrong item')


