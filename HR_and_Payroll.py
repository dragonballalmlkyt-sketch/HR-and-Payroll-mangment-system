#   my first project => HR and Payroll mangment in python
import sqlite3
from datetime import datetime


# this is the firt step in project to create datebase
# we will create a datebase to to store our employee date to acess it later
db = sqlite3.connect('employee.db')
cursor = db.cursor()  
cursor.execute('''CREATE TABLE IF NOT EXISTS employee
                (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                job_title TEXT NOT NULL,
                basic_salary INTEGER NOT NULL,
                hire_date TEXT ,
                status TEXT NOT NULL
                )
                ''')

cursor.execute('''CREATE TABLE IF NOT EXISTS user
               (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                 username TEXT NOT NULL,
                 password_hash TEXT NOT NULL,
                 role TEXT NOT NULL,
                 employee_id INTEGER NOT NULL,
                 FOREIGN KEY(employee_id) REFERENCES employee(id)
                )
                ''')
# will create table to store attendece the least important one
cursor.execute('''CREATE TABLE IF NOT EXISTS attendance
               (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               employee_id INTEGER NOT NULL,
               date TEXT,
               check_in TEXT NOT NULL,
               check_out TEXT NOT NULL,
                FOREIGN KEY(employee_id) REFERENCES employee(id)
               )
               ''')

# the most import one the payroll datebase
cursor.execute('''CREATE TABLE IF NOT EXISTS payroll
               (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               employee_id INTEGER NOT NULL,
               month INTEGER NOT NULL,
               year INTEGER NOT NULL,
               basic_salary INTEGER NOT NULL,
               overtime INTEGER,
               bonuses INTEGER,
               deductions INTEGER,
               FOREIGN KEY(employee_id) REFERENCES employee(id)
               )
               ''')

# # this is a testing date to use if you need to test the code and don't have any availble date
# cursor.execute('''INSERT INTO employee (name, job_title, basic_salary, hire_date, status) 
#                   VALUES (?, ?, ?, ?, ?)''', 
#                ('Ahmed Ali', 'Python Developer', 8000, '2023-01-10', 'True'))

# cursor.execute('''INSERT INTO employee (name, job_title, basic_salary, hire_date, status) 
#                   VALUES (?, ?, ?, ?, ?)''', 
#                ('Sara Mohamed', 'HR Manager', 9000, '2023-02-15', 'True'))

# cursor.execute('''INSERT INTO user (username, password_hash, role, employee_id) 
#                   VALUES (?, ?, ?, ?)''', 
#                ('ahmed88', '123456', 'Employee', 1))

# cursor.execute('''INSERT INTO user (username, password_hash, role, employee_id) 
#                   VALUES (?, ?, ?, ?)''', 
#                ('sara_admin', 'admin77', 'Admin', 2))

# cursor.execute('''INSERT INTO attendance (employee_id, date, check_in, check_out) 
#                   VALUES (?, ?, ?, ?)''', 
#                (1, '2023-10-01 08:00:00', 'True', 'False'))
# cursor.execute('''INSERT INTO attendance (employee_id, date, check_in, check_out) 
#                   VALUES (?, ?, ?, ?)''', 
#                (1, '2023-10-01 16:00:00', 'False', 'True'))

# cursor.execute('''INSERT INTO attendance (employee_id, date, check_in, check_out) 
#                   VALUES (?, ?, ?, ?)''', 
#                (1, '2023-10-02 08:00:00', 'True', 'False'))
# cursor.execute('''INSERT INTO attendance (employee_id, date, check_in, check_out) 
#                   VALUES (?, ?, ?, ?)''', 
#                (1, '2023-10-02 17:00:00', 'False', 'True'))


# cursor.execute('''INSERT INTO payroll (employee_id, month, year, basic_salary, overtime, bonuses, deductions) 
#                   VALUES (?, ?, ?, ?, ?, ?, ?)''', 
#                (1, 10, 2023, 8000, 5, 200, 0))

# db.commit()


# this is the second step to creat an oop system to store and edit in the datebase

# in this class we will handle most of the operation that happen for employee in the system
class Employee:

    def __init__(self,id,name,job_title,basic_salary,hire_date):
        ''' the date of employee will be stored here temporary'''
        self.id = id
        self.name = name
        self.job_title = job_title
        self.basic_salary = basic_salary
        self.hire_date = hire_date
        self.status = False
        self.__password = '8846957mm' # this is a password i created to improve of this programme is security (not that important)

    def add_employee(self,password):
        ''' this method will take password and open this method to any employee in the datebase and the system '''
        if self.__password == password:
            self.status = True
            cursor.execute('INSERT INTO employee (name , job_title, basic_salary, hire_date, status) VALUES ( ?, ?, ? ,?, ?)', 
                            (self.name, self.job_title, self.basic_salary,self.hire_date,self.status) )
            
        else:
            raise ValueError("this password is incorrect")
        db.commit()
        self.id = cursor.lastrowid

            

    def remove_employee(self,password,name):
        '''this metod will take password and remove all employee date'''
        self.name = name
        if self.__password == password:
            cursor.execute('DELETE FROM employee WHERE name = (?)',
                          (self.name,)
                          )
        else:
            raise ValueError("this password is incorrect")
        db.commit()

            
    def update_employee(self,password,id, name,job_title,basic_salary):
        ''' this method will take password and update the specific info about this employee and must take all required input'''

        if self.__password == password:
            cursor.execute('''
                          UPDATE employee
                          SET  name = ?, job_title = ?, basic_salary = ?, status = ?
                          WHERE id = ?''',
                          (name, job_title, basic_salary, True, self.id)
                          )
            
        else:
            raise ValueError("this password is incorrect")
        self.id = cursor.lastrowid
        db.commit()


class User:
    def __init__(self):
        self.logging = False

    def login(self,username,password,role,employee_id):
        ''' this method will log only the correct password'''
        cursor.execute("SELECT password_hash FROM user WHERE username = ? AND role = ? AND employee_id = ?",
                       (username, role,employee_id))
        result = cursor.fetchone()
        
        if result is None:
            print("sorry,User not found")

        elif password == result[0]:
            print("logging In has succesfully worked")
            self.logging = True
        
        else:
            print("sorry something went wrong\nplease try another username or password")


    def logout(self):
        '''this method will logout only who logged in'''
        if self.logging:
            self.logging = False 
            print("logging out has beeen succful")
        else:
            print("no user is currently logged in")


class Attendance:
    def __init__(self, id,employee_id):
        self.id = id
        self.employee_id = employee_id

    def _get_last_status(self):

        cursor.execute('''SELECT check_in FROM attendance 
                          WHERE employee_id = ? 
                          ORDER BY id DESC LIMIT 1''', (self.employee_id,))
        result = cursor.fetchone()
        return result[0] if result else None

    def checking_in(self):
        '''this method will store the date of checking in one time in day only'''
        last_status = self._get_last_status()
        if last_status == "True":
            print("you have already checked in")
            return

        self._save_to_db(check_in=True, check_out=False)

    def checking_out(self):
        '''this method will store the date of checking out one time in day only'''
        last_status = self._get_last_status()
        if last_status == "False" or last_status is None:
            print("you have already checked out")
            return

        self._save_to_db(check_in=False, check_out=True)

    def _save_to_db(self, check_in, check_out):
        '''this method will store the date of checking in and out methods in the datebase'''
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''INSERT INTO attendance (employee_id, date, check_in, check_out) 
                        VALUES ( ?, ?, ?, ?)''', (self.employee_id, time_now, str(check_in), str(check_out)))
        db.commit()
        self.id = cursor.lastrowid


class Payroll:
    def __init__(self,employee_id):
        self.employee_id = employee_id



    def calc_work_hours(self):
        '''this method will calc hours depending in the employee is checking in and out '''
        cursor.execute('''SELECT date, check_in FROM attendance 
                          WHERE employee_id = ? 
                          ORDER BY date ASC''', (self.employee_id,))
        logs = cursor.fetchall()

        total_seconds = 0
        temp_check_in_time = None
        for log_time,is_checking in logs:
            current_time = datetime.strptime(log_time,"%Y-%m-%d %H:%M:%S")
            if is_checking == "True":
                temp_check_in_time = current_time

            elif is_checking == "False" and temp_check_in_time is not None:
                working_time = current_time - temp_check_in_time
                total_seconds += working_time.total_seconds()
                temp_check_in_time = None

        total_hours = total_seconds / 3600
        return round(total_hours,3)
        
    def calc_salary(self, total_hours):
        '''this method will calc salary depending in the hours of working'''
        self.price = total_hours
        total_salary = 0
        expected_hour_time = 176
        bonus = 500
        if total_hours > expected_hour_time:
            overtime = total_hours - expected_hour_time
            total_salary = ( (expected_hour_time + overtime) * 50  + bonus)


        elif expected_hour_time > total_hours:
            dept_hours = expected_hour_time - total_hours
            total_salary = ( (expected_hour_time - dept_hours) * 50 )

        return total_salary


# now for the main menu for the user
print("Welcome to HR & Payroll System")
print("roles: 1- Admin, 2-employee , 3-user ")
# we will take the role to define hoe to approach the user
role = input("Enter your role: ").capitalize().strip()



if role == "Admin":
    # will take the needed information of the admin to sure he is the admin
    options = int(input("please choose number: 1:add employee 2: update employee date 3: delete employee date : "))
    job_title = input("Enter the employee is job title: ")
    date = datetime.now()
    basic_salay = int(input("Enter the employee is salary: "))
    password = input("Enter the password: ")

    # all of three need the password to make sure he is a trusted Admin
    
# after accepting the admin we will let him handle operations with the specific employee
    if options == 1:
        # first we will add new employee with all info about the new employee
        epmloyee_id = input("Enter employee ID: ")
        employee_job_title = input("Enter the employee is job title: ")
        employee_date = datetime.now()
        employee_basic_salay = int(input("Enter the employee is salary: ")) # this salary is special one Admin will decide not the payroll
        employee_name = input("Enter your name: ")  
        employee = Employee(id, employee_name, employee_job_title, employee_basic_salay,employee_date)     
        employee.add_employee(password)
        print("employee has been added succesfully")
  

    elif options == 2:
        # we will update all information about the employee to make sure no mistake happens
        new_id = input("Enter your ID: ")
        new_name = input("Enter your name: ")
        new_job_title = input("Enter the employee is job title")
        new_basic_salay = int(input("Enter the employee is salary"))
        date = datetime.now()
        employee = Employee(new_id,new_name,new_job_title,new_basic_salay,date)

        employee.update_employee(password,new_id,new_name,new_job_title,new_basic_salay)

    elif options == 3:
        # we will delete information about the employee
        epmloyee_id = input("Enter employee ID: ")
        employee_job_title = input("Enter the employee is job title: ")
        employee_date = datetime.now()
        employee_basic_salay = int(input("Enter the employee is salary: "))
        employee_name = input("Enter your name: ")  
        employee = Employee(id, employee_name, employee_job_title, employee_basic_salay,employee_date)    
        employee.remove_employee(password, employee_name)


# now we will apprach to the employee of the system
elif role == "Employee":


    # in these two methid we will let employee to check in or check out and make sure that will not do it again the same day
    options = int(input("please choose number: 1:check In , 2:check Out, 3:See your salary : "))
    employee_id = int(input("Enter your employee ID: "))
    id = input("Enter your own ID: ")
    if options == 1:
        print("Processing Check-in... ")
        Attend = Attendance(id,employee_id)
        Attend.checking_in()
        print(f"Check-In recorded at {datetime.now().strftime('%H:%M:%S')} succesfully ")
    elif options == 2:
        print("Processing Check-Out... ")
        Attend = Attendance(id,employee_id)
        Attend.checking_out()
        print(f"Check-Out recorded at {datetime.now().strftime('%H:%M:%S')} succesfully ")

    # we will calc the employee is salary depending in some date (salary,bonus,dedcation,overtime)
    elif options == 3:
        payroll = Payroll(employee_id)
        hours = payroll.calc_work_hours()
        salary = payroll.calc_salary(hours)

        print(f"your salary is \n{salary} \nwith about {hours} of Hours")

# all the user can do in this programme is to logging in or out and inserted into the database
elif role == 'User':
    options = int(input("please choose a number: 1:logging In, 2: logging Out: "))
    

    if options == 1:
        username = input("Enter your username: ")
        password = input("Enter the password: ")
        employee_id = input("Enter your employee ID: ")
        role = input("Enter your role: ")
        User = User()
        User.login(username, password, role, employee_id)

    if options == 2:
        User = User()
        User.logout()
else:
    print("sorry,this role is not found")

db.close()