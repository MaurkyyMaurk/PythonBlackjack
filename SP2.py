
P_Data = []
G_Data = []

first_time = True
Ended = False

Player_Up = ''
Game_Up = ''


def mainmenu():
    print("1 Make a player\n2 Choose a player\n3 Initialize a game\n4 Choose a game\n5 Play a game\n6 Play automated\n7 Exit")
def blackjackmenu():
    print("1 Hit\n2 Stand\n3 Double down\n4 Surrender\n5 Check odds")
def blackjackmenu2():
    print("1 Hit\n2 Stand")

class Player():
    def __init__(self,name,money,strategy = 'standard'): # DONE
        self.name = name
        self.money = money
        self.strategy = strategy
        self.index = ''

class Game():
    def __init__(self, name, num_decks, standardbet): # DONE
        self.suits = ['C','D','H','S']
        self.values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        self.scores = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'1':10} # TO BE USED IN GENERAL
        self.scores2 = {'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'1':10} # TO BE USED IN ODDS
        self.scores3 = {'A':11,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'1':10} # TO BE USED IN AUTOMATION
        self.cardlist = []
        self.orgcardlist = []
        self.bet = standardbet
        self.oldbet = standardbet
        self.retreat = False

        for k in range(num_decks):
            for i in self.suits:
                for j in self.values:
                    self.cardlist.append((j,i))

        for i in range(len(self.cardlist)):
            x = self.cardlist[i]
            self.orgcardlist.append(x[0] + '-' + x[1])

        self.PC = [1,3]
        self.DC = [0,2]
        self.x = 3

    def presentation(self): # USED FOR INITIAL AND MIDGAME # DONE
        print('Dealer: ' + self.orgcardlist[0] + ',' + '?-?')
        print('Player: ', end='')

        for i in range(len(self.PC)):
            if i == (len(self.PC) - 1):
                print(self.orgcardlist[self.PC[i]])
            else:
                print(self.orgcardlist[self.PC[i]],end=',')

    def scoring(self): # DONE
        Dealer_Value = []
        Player_Value = []
        D_A = False
        P_A = False
        no_of_DA = 0
        no_of_PA = 0

        for i in range(len(self.DC)):
            Dealer_Value.append(self.orgcardlist[self.DC[i]][0])

        for i in range(len(self.PC)):
            Player_Value.append(self.orgcardlist[self.PC[i]][0])

        self.Dealer_Score = 0
        self.Player_Score = 0

        for i in Dealer_Value:
            if i == 'A':
                D_A = True
                no_of_DA += 1
            else:
                self.Dealer_Score += self.scores.get(i)
            
        for i in Player_Value:
            if i == 'A':
                P_A = True
                no_of_PA += 1
            else:
                self.Player_Score += self.scores.get(i)
        
        if D_A == True:
            for i in range(no_of_DA):
                if self.Dealer_Score >= 11:
                    self.Dealer_Score += 1
                else:
                    self.Dealer_Score += 11
        
        if P_A == True:
            for i in range(no_of_PA):
                if self.Player_Score >= 11:
                    self.Player_Score += 1
                else:
                    self.Player_Score += 11

    def hit(self): # DONE
        self.x += 1
        self.PC.append(self.x)
        self.scoring()
    
    def dhit(self): # DONE
        while self.Dealer_Score < 17: # This should repeat the thing until the dealer has a score of atleast 17
            self.x += 1
            self.DC.append(self.x)
            self.scoring()

    def stand(self): # DONE
        self.scoring()
    
    def doubledown(self): # DONE
        self.bet = self.bet*2
        self.hit()
        self.scoring()
    
    def surrender(self): # DONE
        self.retreat = True


# Initializations
P_Data.append(["default", 89000])
G_Data.append(['defaultgame',8,10])

card_input = input()
ci_formatted = card_input.split(',')

while True:
    mainmenu()
    command = input()
    def end(): # DONE

            Ended = True

            print('Final Cards')
            print('Dealer: ', end='')

            for i in range(len(Game_Up.DC)):
                if i == (len(Game_Up.DC)-1):
                    print(Game_Up.orgcardlist[Game_Up.DC[i]])
                else:
                    print(Game_Up.orgcardlist[Game_Up.DC[i]],end=',')
            
            print('Dealer sum: ' + str(Game_Up.Dealer_Score))
            print('Player: ',end='')

            for i in range(len(Game_Up.PC)):
                if i == (len(Game_Up.PC) - 1):
                    print(Game_Up.orgcardlist[Game_Up.PC[i]])
                else:
                    print(Game_Up.orgcardlist[Game_Up.PC[i]],end=',')
            
            print('Player sum: ' + str(Game_Up.Player_Score))

            if Game_Up.retreat == False:
                if Game_Up.Player_Score < 22 and Game_Up.Dealer_Score < 22:
                    if Game_Up.Player_Score > Game_Up.Dealer_Score:
                        print("Player wins")
                        print(Player_Up.money)
                        Player_Up.money += Game_Up.bet
                        print(Player_Up.money)
                    elif Game_Up.Player_Score == Game_Up.Dealer_Score:
                        print("Tie")
                        print("No effect on money")
                    else:
                        print('House wins')
                        print(Player_Up.money)
                        Player_Up.money = Player_Up.money - Game_Up.bet
                        print(Player_Up.money)
                elif Game_Up.Player_Score > 21:
                    print('House wins')
                    print(Player_Up.money)
                    Player_Up.money = Player_Up.money - Game_Up.bet
                    print(Player_Up.money)
                elif Game_Up.Dealer_Score > 21:
                    print("Player wins")
                    print(Player_Up.money)
                    Player_Up.money += Game_Up.bet
                    print(Player_Up.money)
            else:
                 print('House wins')
                 print(Player_Up.money)
                 Player_Up.money = Player_Up.money - (round(Game_Up.bet / 2))
                 print(Player_Up.money)
            
            P_Data[Player_Up.index][1] = Player_Up.money
            # REMOVING THE CARDS
            for i in range(Game_Up.x+1):
                Game_Up.orgcardlist.pop(0)
            
            # CLEANING THINGS UP
            Game_Up.PC = [1,3]
            Game_Up.DC = [0,2]
            Game_Up.x = 3
            Game_Up.bet = Game_Up.oldbet

    if command == '1': # DONE
        Player_Details = input()
        Player_Formatted = Player_Details.split(",")
        P_Data.append(Player_Formatted)

    elif command == '2': # DONE
        
        P_Data.sort()

        for i in range(len(P_Data)):
            print(str(i + 1) + ' ' + str(P_Data[i][0]) + ' ' + str(P_Data[i][1]))

        # Player Selection

        P_Selected = int(input())
        Selected_P_Name = P_Data[P_Selected - 1][0]
        Selected_P_Money = int(P_Data[P_Selected - 1][1])

        Player_Up = Player(Selected_P_Name,Selected_P_Money)

    elif command == '3': # DONE
        Game_Details = input()
        Game_Formated = Game_Details.split(',')
        G_Data.append(Game_Formated)

    elif command == '4': # DONE

        G_Data.sort()

        for i in range(len(G_Data)):
            print(str(i + 1) + ' ' + str(G_Data[i][0]) + ' ' + str(G_Data[i][2]))
        
        # Game Selection

        G_Selected = int(input())
        Selected_G_Name = G_Data[G_Selected - 1][0]
        Selected_G_Deck = int(G_Data[G_Selected - 1][1])
        Selected_G_Bet = int(G_Data[G_Selected - 1][2])

        Game_Up = Game(Selected_G_Name,Selected_G_Deck,Selected_G_Bet)
        Game_Up.orgcardlist = ci_formatted
        Game_Up.cardlist = ci_formatted

    elif command == '5': # HOPEFULLY DONE
        # Refresh in case of changes
        # Selected_P_Money = int(P_Data[P_Selected - 1][1])

        Player_Up.index = (P_Selected - 1)
        Game_Up.presentation()

        blackjackmenu()

        Selected_Option = int(input())

        if Selected_Option == 1:
            print('Hit')
            Game_Up.hit()
            Game_Up.presentation()
            
            while Game_Up.Player_Score < 22:
                blackjackmenu2()
                Selected_Option = int(input())

                if Selected_Option == 1:
                    Game_Up.hit()
                    Game_Up.presentation()
                if Selected_Option == 2:
                    break
            
            if Game_Up.Player_Score > 21:
                print('Bust')
                end()
            else:
                Game_Up.stand()
        
        if Selected_Option == 2:
            print("Stand")
            Game_Up.stand()
            Game_Up.dhit()
            end()
        
        if Selected_Option == 3:
            print("Double Down")
            Game_Up.doubledown()
            Game_Up.presentation()
            Game_Up.dhit()
            end()

        if Selected_Option == 4:
            print('Surrender')
            Game_Up.scoring()
            Game_Up.surrender()
            end()

        if Selected_Option == 5:
            #print('Check Odds')
            y = 0
            z = 0
            Game_Up.scoring()
            for i in range((Game_Up.x + 1),len(Game_Up.cardlist)):
                theoretical_value = Game_Up.scores2.get(Game_Up.cardlist[i][0])
                if (theoretical_value + Game_Up.Player_Score) < 22:
                    y += 1
                    z += 1
                else:
                    z += 1
            print('Odds that hand value will still be 21 or below: ' + str(y) + '/' + str(z))

            blackjackmenu()

            Selected_Option = int(input())

            if Selected_Option == 1:
                print('Hit')
                Game_Up.hit()
                Game_Up.presentation()

                while Game_Up.Player_Score < 22:
                    blackjackmenu2()
                    Selected_Option = int(input())

                    if Selected_Option == 1:
                        Game_Up.hit()
                        Game_Up.presentation()
                    if Selected_Option == 2:
                        break
            
                if Game_Up.Player_Score > 21:
                    print('Bust')
                    end()
                else:
                    Game_Up.stand()
        
            if Selected_Option == 2:
                print("Stand")
                Game_Up.stand()
                Game_Up.dhit()
                end()
        
            if Selected_Option == 3:
                print("Double Down")
                Game_Up.doubledown()
                Game_Up.presentation()
                Game_Up.dhit()
                end()

            if Selected_Option == 4:
                print('Surrender')
                Game_Up.scoring()
                Game_Up.surrender()
                end()

    elif command == '6':
        # Refresh in case of changes
        Selected_P_Money = int(P_Data[P_Selected - 1][1])
        Hit = False
        Ended = False

        Player_Up.index = (P_Selected - 1)
        Game_Up.presentation()
        Game_Up.scoring()

        blackjackmenu()
        Dealer1 = Game_Up.scores3.get(Game_Up.cardlist[0][0])
        PlayerScore = Game_Up.Player_Score

        while Ended == False:
            PlayerScore = Game_Up.Player_Score
            if Hit == True:
                if ((16 < PlayerScore < 22) and (1 < Dealer1 < 12)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                elif ((12 < PlayerScore < 17) and (1 < Dealer1 < 7)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                elif ((PlayerScore == 12) and (3 < Dealer1 < 7)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                else:
                    print('Hit')
                    Game_Up.hit()
                    Game_Up.presentation()
                    Hit = True

                    if Game_Up.Player_Score > 21:
                        print('Bust')
                        end()
                        Ended = True
                    else:
                        blackjackmenu2()
            elif Hit == False:
                if ((17 < PlayerScore < 22) and (1 < Dealer1 < 12)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                
                elif ((PlayerScore == 17) and (1 < Dealer1 < 11)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                
                elif ((PlayerScore == 17) and (Dealer1 == 11)):
                    print('Surrender')
                    Game_Up.scoring()
                    Game_Up.surrender()
                    end()
                    Ended = True
                
                elif ((12 < PlayerScore < 17) and (1 < Dealer1 < 7)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                
                elif ((PlayerScore == 12) and (3 < Dealer1 < 7)):
                    print("Stand")
                    Game_Up.stand()
                    Game_Up.dhit()
                    end()
                    Ended = True
                
                elif ((PlayerScore == 16) and (8 < Dealer1 < 12)):
                    print('Surrender')
                    Game_Up.scoring()
                    Game_Up.surrender()
                    end()
                    Ended = True
                
                elif ((PlayerScore == 15) and (9 < Dealer1 < 12)):
                    print('Surrender')
                    Game_Up.scoring()
                    Game_Up.surrender()
                    end()
                    Ended = True
                elif ((PlayerScore == 11) and (1 < Dealer1 < 12)):
                    print("Double Down")
                    Game_Up.doubledown()
                    Game_Up.presentation()
                    Game_Up.dhit()
                    end()
                    Ended = True
                elif ((PlayerScore == 10) and (1 < Dealer1 < 10)):
                    print("Double Down")
                    Game_Up.doubledown()
                    Game_Up.presentation()
                    Game_Up.dhit()
                    end()
                    Ended = True
                elif ((PlayerScore == 9) and (2 < Dealer1 < 7)):
                    print("Double Down")
                    Game_Up.doubledown()
                    Game_Up.presentation()
                    Game_Up.dhit()
                    end()
                    Ended = True
                else:
                    print('Hit')
                    Hit = True
                    Game_Up.hit()
                    Game_Up.presentation()

                    if Game_Up.Player_Score > 21:
                        print('Bust')
                        end()
                        Ended = True
                    else:
                        blackjackmenu2()
    elif command == '7':
        break
