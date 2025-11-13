from pyscript import document, display

def general_weighted_average(e):
    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    # float() to convert string input to float for decimal values

    first_name = first_name.title() # .title() to capitalize the first letter of each word in the first name
    last_name = last_name.title() # .title() to capitalize the first letter of each word in the last name

    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE'] # LIST (mutable) declaring subjects

    units_subject = (5, 3, 2, 1) # TUPLE (immutable) corresponding units for each subject (main subjects like science, math, english have 5 units each which makes them more important than others) also represents the hours per week spent by the subject
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1) # formula to compute weighted sum of grades with their corresponding units
    total_units = (5 * 3) + 3 + 2 + 1 # total units calculation. 5 is multiplied by 3 because there are 3 subjects with 5 units each
    gwa = weighted_sum / total_units # formula to compute general weighted average

    summary = f"""{subjects[0]}: {science:.0f}\t
{subjects[1]}: {math:.0f}\t
{subjects[2]}: {english:.0f}\t
{subjects[3]}: {filipino:.0f}\t
{subjects[4]}: {ict:.0f}\t
{subjects[5]}: {pe:.0f}\t
    """ # f-string to format the summary of grades and insert variables into the string
        # .0f to format the float to 0 decimal places
        # [] calling indexes to retrieve info from the subjects variable
    summary_details = f"""Summary of Grades:\n
{summary}"""
    gwa_details = f"""Your general weighted average is {gwa:.2f}"""

    if gwa == 0 or gwa > 100 or gwa < 0: # condition to check if gwa is 0 or greater than 100 or less than 0
        document.getElementById("output1").innerHTML = "Please enter valid grades to compute GWA." # error message if invalid grades are entered
        return

    display(f'Name: {first_name} {last_name}', target="student_info") # display the full name of the student in the student_info area in html
    document.getElementById("summary").innerHTML = f"<pre>{summary_details}</pre>" # display the summary of grades in the summary area in html
    document.getElementById("output1").innerHTML = f"<pre>{gwa_details}</pre>" # display the computed general weighted average with 2 decimal places in the output1 area in html
    