from pyscript import display, document

def FINDING_AVERAGE(e): 
    numF = float(document.getElementById("Fnum").value) #we get the values here through get element by id
    numS = float(document.getElementById("Snum").value)
    avgF = (numF + numS)/2 #This is the formula for getting the average of two items
    display(avgF, target= "Favg")
    if avgF >= 75:  #inequality to determine wether or not the grade has passed
        display("Passed", target = "Fans")
    else:
        display("Failed", target = "Fans")
