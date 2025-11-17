class ForColorVanDelivery:
    global C1,C2,C3,C4,C5
    #constraints
    def C1(Van,Color):
        if Van == 'Van1' and Color == "Green":
            return False
        return True
    
    def C2(Van,Color):
        if Van == "Van4" and not Color == 'Red':
            return False
        return True
    
    def C3(VanList,Van,Color): #[0] van and [1] is color
        for i in VanList:
            if i[1] == Color or i[0] == Van:
                return False
        return True
    
    def C4(Van,Color):
        if Van == "Van1":
            if  Color == "Red" or  Color == "Blue":
                return True
            return False
        return True
    
    def C5(Van,Color):
        if Van == "Van3":
            if Color == "Yellow" or Color == "Blue":
                return True
            return False
        return True 
    
    global ColorList,VanList,Check
    ColorList = ["Red","Blue","Yellow","Green"]
    VanList = ["Van1","Van2","Van3","Van4"]
    Result = []
    
    def Check(Result:list):
        for Van in VanList:
            VanDomain = []
            for Color in ColorList:
                print(Van,Color)
                if C1(Van,Color) == True and C2(Van,Color) == True and C3(Result,Van,Color) == True and C4(Van,Color) == True  and C5(Van,Color) == True:
                    VanDomain.append([Van,Color])
                    print("Accept")
            
            if len(VanDomain) == 1:
                Result.append([VanDomain[0][0],VanDomain[0][1]])
                if len(Result) == 4:
                    return Result
                else:
                    return Check(Result)
            
        

    print(Check(Result))


        
