# Import flask and its components
from flask import *

# import the pymysql module - It helps us to create connection between python flask and mysql- database
import pymysql

# Create a flask application and give it a name
app = Flask (__name__)


# below is the sign up route
@app.route("/api/signup",methods = ["POST"])
def signup():
    if request.method=="POST":
       #  Extract the different details entered on the formnumber2 = request.form ["number2"]
       username = request.form["username"]
       email = request.form["email"]
       password = request.form["password"]
       phone = request.form["phone"]

    #    by the use of the print function lets print all those details sent with the upcoming request
    #    print(username,email,password,phone)

      # establish a connection between flask/python and mysql
       connection = pymysql.connect(host="localhost",user="root",password="",database="sokogardenonline")
    #    create a cursor to execute the sql queries
       cursor = connection.cursor()
    

    # structure an sql to insert the details recieved from the form
    # the %s is a placeholder - a paceholder stands in place of an actualvalue ie we shall replace them later 
    sql = "INSERT INTO users(username,email,phone,password) VALUES(%s,%s,%s,%s)"

    # create a tuple that will hold all the data gotten from the form
    data = (username,email,phone,password)

    # by use of the cursor ,execute the sql as you replace the placeholder with the actaul values
    cursor.execute(sql,data) 

    # commit the changes to the database
    connection.commit()


      
    return jsonify({"message": "User registered successfully."})

# Below is the log in/sign in route
@app.route("/api/signin",methods=["POST"])
def signin():
    if request.method =="POST":
        # extract the two details entered on the form
        email = request.form["email"]
        password = request.form["password"]

        # print out the details entered
        # print(email,password)

        # create/establish a connection to the database
        connection = pymysql.connect(host="localhost",user="root",password="",database="sokogardenonline")

        # Create a cursor
        cursor = connection.cursor(pymysql.cursors.DictCursor)

        # structure the sql query that will check whether the email and the password are correct
        sql = "SELECT * FROM users WHERE email = %s AND password = %s"

        # put the data received from the form into tuple
        data = (email,password)

        # by use of the cursor execute the sql
        cursor.execute(sql,data)

        # check whether there are rows returned and store the same on a variable
        count = cursor. rowcount

        # If the are record return it means the password and the email are correct otherwise it means they are wrong
        if count == 0:
            return jsonify({"message":"Login failed."})
        else:
            # There must be a user so we create a variable that will hold the details of the user fetched from the database.
            user =cursor.fetchone()
            # return the details to the frontend as well as a message
            return jsonify({"message":"User logged in successfully.", "user":user})



       




# Run the application
app.run(debug=True)