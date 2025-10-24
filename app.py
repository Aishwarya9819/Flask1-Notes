from flask import Flask,request,render_template,redirect,url_for,flash,session,send_file
from flask_session import Session
from otp import genotp
from cmail import send_mail
from stokendata import endata, dedata
from io import BytesIO
import mysql.connector
import flask_excel as excel
from mimetypes import guess_type
import re
mydb=mysql.connector.connect(user='root',password='peddisweety@9819',host='localhost',database='snmdb')
app=Flask(__name__)
excel.init_excel(app) #integrating / initilizing the ecxel app

app.config['SESSION_TYPE']='filesystem'
Session(app)
app.secret_key='privatekey123'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username=request.form['username']
        usermail=request.form['usermail']
        password=request.form['password']
        # checking the existance of the mail
        cursor = mydb.cursor(buffered=True)
        cursor.execute('select count(*) from user where usermail=%s',[usermail])
        count_usermail=cursor.fetchone() #acc exits means(1,) will show else (0,)
        if count_usermail[0]==0:
            gotp=genotp() #server otp
            userdata={'username':username,'usermail':usermail,'password':password,'otp':gotp}
            subject="Your OTP Code"
            body=f"Hello {username},\n\nYour OTP code is: {gotp}\n\nThank you!"
            send_mail(to=usermail, subject=subject, body=body)
            flash('OTP has been sent to your email address. Please verify.')
            return redirect(url_for('otpverify', udata=endata(data=userdata)))  #encrypting otp data
        # to change the format of spacing select text and enter tab
        elif count_usermail[0] == 1:
            flash('User already exist check email to verify')
            return redirect(url_for('register'))
    return render_template('register.html')

# @app.route('/otpverify/<udata>',methods=['GET','POST'])
# def otpverify(udata):
#     if request.method == 'POST':
#         user_otp=request.form['otp']
#         de_userotp =dedata(udata)
#         if de_userotp['otp'] == user_otp:
#             cursor=mydb.cursor(buffered=True)
#             cursor.execute("INSERT INTO user (username, usermail, password) VALUES (%s, %s, %s)",[de_userotp['username'],de_userotp['usermail'],de_userotp['password']])
#             mydb.commit()
#             cursor.close()
#             flash(f'Successfully Registered {de_userotp["username"]}')
#             return redirect(url_for('userlogin'))
#         else:
#             flash('Invalid OTP. Please try again.')
#             return redirect(url_for('otpverify', udata=udata))
#     return render_template('otp.html')

@app.route('/otpverify/<udata>', methods=['GET', 'POST'])
def otpverify(udata):
    if request.method == 'POST':
        user_otp = request.form['otp']
        de_userotp = dedata(udata)
        if de_userotp['otp'] == user_otp:
            cursor = mydb.cursor(buffered=True)
            # Check if email already exists
            cursor.execute("SELECT COUNT(*) FROM user WHERE usermail = %s", [de_userotp['usermail']])
            if cursor.fetchone()[0] > 0:
                flash("Email is already registered. Please login.")
                cursor.close()
                return redirect(url_for('userlogin'))
            # Insert user if not duplicate
            cursor.execute(
                "INSERT INTO user (username, usermail, password) VALUES (%s, %s, %s)",
                [de_userotp['username'], de_userotp['usermail'], de_userotp['password']]
            )
            mydb.commit()
            cursor.close()
            flash(f'Successfully Registered {de_userotp["username"]}')
            return redirect(url_for('userlogin'))
        else:
            flash('Invalid OTP. Please try again.')
            return redirect(url_for('otpverify', udata=udata))
    return render_template('otp.html')


@app.route('/userlogin',methods=['GET','POST'])
def userlogin():
    if not session.get('user'):
        if request.method == 'POST':
            login_usermail=request.form['usermail']
            login_password=request.form['password']
            cursor=mydb.cursor(buffered=True)
            cursor.execute("SELECT count(usermail) FROM user WHERE usermail=%s",[login_usermail])
            count_usermail=cursor.fetchone()
            print(count_usermail)
            if count_usermail[0]==1:
                cursor.execute("SELECT password FROM user WHERE usermail=%s",[login_usermail])
                stored_password=cursor.fetchone()
                if stored_password[0]==login_password:
                    session['user']=login_usermail 
                    return redirect(url_for('dashboard'))
                else:
                    flash('Invalid Password')
                    return redirect(url_for('userlogin'))
            else:
                flash('Invalid Usermail')
                return redirect(url_for('userlogin'))
        return render_template('login.html')
    else:
        return redirect(url_for('dashboard'))

@app.route('/dashboard')
def dashboard():
    if session.get('user'):
        return render_template('dashboard.html')
    else:
        flash('Please Login First')
        return redirect(url_for('userlogin'))

@app.route('/userlogout')
def userlogout():
    if session.get('user'):
        session.pop('user',None)
        return redirect(url_for('userlogin'))

@app.route('/addnotes',methods=['GET','POST'])
def addnotes():
    if session.get('user'):
        if request.method=='POST':
            print(request.form)
            title=request.form['title']
            description=request.form['description']
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select userid from user where usermail=%s',[session.get('user')])
            user_id=cursor.fetchone()#show the userid according login email(1,)
            cursor.execute('insert into notesdata(title,description,added_by) values(%s,%s,%s)',[title,description,user_id[0]])
            mydb.commit()
            flash('notes successfully stored')
        return render_template('addnotes.html')
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/view_allnotes')
def view_allnotes():
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select userid from user where usermail=%s',[session.get('user')])
        user_id=cursor.fetchone()
        cursor.execute('select notesid,title,created_at from notesdata where added_by=%s',[user_id[0]])
        stored_notesdata=cursor.fetchall()
        print(stored_notesdata)
        return render_template('view_allnotes.html',ndata=stored_notesdata) 
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/view_notes/<nid>')
def view_notes(nid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from notesdata where notesid=%s',[nid])
        stored_notesdata=cursor.fetchone()
        print(stored_notesdata)
        return render_template('view_notes.html',stored_notesdata=stored_notesdata)
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/delete_notes/<nid>')
def delete_notes(nid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('delete from notesdata where notesid=%s',[nid])
        #for delete means we have to commit using mydb
        mydb.commit()
        cursor.close()
        flash('notes deleted successfully!')
        return redirect(url_for('view_allnotes'))
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/update_notes/<nid>',methods=['GET','POST'])
def update_notes(nid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from notesdata where notesid=%s',[nid])
        stored_notesdata=cursor.fetchone()
        print(stored_notesdata)
        if request.method=='POST':
            updated_title=request.form['title']
            updated_description=request.form['description']
            cursor=mydb.cursor(buffered=True)
            cursor.execute('update notesdata set title=%s, description=%s where notesid=%s',[updated_title,updated_description,nid])
            mydb.commit()
            cursor.close()
            flash('notes updated successfully')
            return redirect(url_for('view_notes',nid=nid))
        return render_template('update_notes.html',stored_notesdata=stored_notesdata)
    # in flask it can add put method else we can use js code in html
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/fileupload',methods=['GET','POST'])
def fileupload():
    if session.get('user'):
        if request.method=='POST':
            filedata=request.files['file']
            #print(filedata.filename)   #in cmd shows only file name
            fname=filedata.filename
            fdata=filedata.read()
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select userid from user where usermail=%s',[session.get('user')])
            user_id=cursor.fetchone()
            cursor.execute('insert into file_data(filename,filedata,added_by) values(%s,%s,%s)',[fname,fdata,user_id[0]])
            mydb.commit()
            flash(f'{fname} file added successfully')
            #print(filedata.read()) 
        return render_template('fileupload.html')
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/viewallfiles')
def viewallfiles():
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select userid from user where usermail=%s',[session.get('user')])
        user_id=cursor.fetchone()
        cursor.execute('select fid,filename,created_at from file_data where added_by=%s',[user_id[0]])
        stored_filedata=cursor.fetchall()
        print(stored_filedata)
        #we can use or no need to use print here
        return render_template('viewallfiles.html',fdata=stored_filedata) 
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/view_file/<fid>')
def view_file(fid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from file_data where fid=%s',[fid])
        fdata=cursor.fetchone()
        array_data=BytesIO(fdata[2])
        mime_type, _=guess_type(fdata[1])
        print(mime_type)
        return send_file(array_data,mimetype=mime_type or 'application/octat-stream',as_attachment=False,download_name=fdata[1])
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/download_file/<fid>')
def download_file(fid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select * from file_data where fid=%s',[fid])
        fdata=cursor.fetchone()
        array_data=BytesIO(fdata[2])
        mime_type, _=guess_type(fdata[1])
        print(mime_type)
        return send_file(array_data,mimetype=mime_type or 'application/octat-stream',as_attachment=True,download_name=fdata[1])
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

# @app.route('/deletefile/<fid>')
# def deletefile():
#     cursor=mydb.cursor(buffered=True)
#     cursor.execute('delete from file_data where fid=%s',[fid])
#     mydb.commit()
#     cursor.close()
#     flash('file deleted successfully')
#     return redirect(url_for('viewallfiles'))

@app.route('/deletefile/<fid>') 
def deletefile(fid):
    if session.get('user'):
        cursor=mydb.cursor(buffered=True)  
        cursor.execute('delete from file_data where fid=%s',[fid])
        mydb.commit()
        cursor.close()
        flash('file deleted successfully')
        return redirect(url_for('viewallfiles'))
    else:
        flash('pls login first') 
        return redirect(url_for('userlogin'))   

@app.route('/getexceldata')
def getexceldata():
    if session.get('user'):
        cursor = mydb.cursor(buffered=True)
        cursor.execute('select userid from user where usermail=%s',[session.get('user')])
        user_id = cursor.fetchone() #(1,) it will be in list of tuples
        cursor.execute('select notesid,title,description,created_at from notesdata where added_by=%s',[user_id[0]])
        userdata = cursor.fetchall()
        headings = ['Notesid','Title','Description','Created_at']
        array = [list(i) for i in userdata]
        array.insert(0,headings)
        return excel.make_response_from_array(array,'xlsx',file_name = 'notesexcel')
    else:
        flash('pls login first')
        return redirect(url_for('userlogin'))

@app.route('/search',methods=['GET','POST'])
def search():
    if session.get('user'):
        usersearch=request.form['search']
        strg = ['A-Za-z0-9']
        pattern = re.compile(f'^{strg}',re.IGNORECASE)
        if pattern.match(usersearch):
            cursor=mydb.cursor(buffered=True)
            cursor.execute('select notesid,title,description,created_at from notesdata where notesid like %s or title like %s or description like %s or created_at like %s',[usersearch+'%',usersearch+'%',usersearch+'%',usersearch+'%'])
            resultsearch=cursor.fetchall()
            return render_template('dashboard.html',resultsearch=resultsearch)
        else:
            flash('No search data is given or give the string characters')
            return render_template('dashboard.html')
    else:
        flash('pls login first')
        return redirect(url_for('userlogin'))   

@app.route('/frgtpwd',methods=['GET','POST'])
def frgtpwd():
    if request.method=='POST':
        user_email=request.form['mail']
        cursor=mydb.cursor(buffered=True)
        cursor.execute('select count(*) from user where usermail=%s',[user_email])
        count_usermail=cursor.fetchone() #if account there (1,) and if no account (0,)
        if count_usermail[0]==1:
            subject='reset link for simple notes management system'
            body=f"use the given link for password update {url_for('confirmpwd',udata=endata(data=user_email),_external=True)}"
            send_mail(to=user_email,subject=subject,body=body)
            flash(f'reset link has been sent to given mail {user_email}')
            return redirect(url_for('fgtpwd')) 
        elif count_usermail[0]==0:
            flash('user email not found')
            return redirect(url_for('register'))    
    return render_template('forgotpassword.html') 

@app.route('/confirmpwd/<udata>',methods=['GET','PUT']) 
def confirmpwd(udata):
    if request.method=='PUT': 
        npwd=request.get_json('password')['password'] 
        print(npwd)
        de_udata=dedata(udata)
        cursor=mydb.cursor(buffered=True)
        cursor.execute('update user set password=%s where usermail=%s',[npwd,de_udata]) 
        mydb.commit()
        cursor.close()
        flash(f'new password updated successfully')
        return 'ok'
    return render_template('npassword.html',udata=udata)      

if __name__=='__main__':
    app.run(debug=True,use_reloader=True)



# from flask import Flask,request,render_template,redirect,url_for,flash
# from otp import genotp
# from cmail import send_mail
# #if we dont import then it will show error
# from stokendata import endata,dedata

# import mysql.connector
# mydb=mysql.connector.connect(user="root",password="Peddisweety@9819",host="localhost",db="snmdb")

# app=Flask(__name__)
# #for flash
# app.secret_key = 'code123' #without this it will raise errors
# @app.route('/')
# def home():
#     return render_template('index.html')

# @app.route('/register',methods=['GET','POST'])
# def register():
#     if request.method == 'POST':
#         username=request.form['username']
#         useremail=request.form['useremail']
#         password=request.form['password']
#         gotp=genotp() #server otp
        
#         userdata={"username":username,"useremail":useremail,"password":password,"otp":gotp}

#         #cmail
#         subject = 'OTP for Simple Notes App Management System'
#         body = f'Use the given OTP for verification {gotp}'
#         send_mail(to=useremail,subject=subject,body=body)
#         #return gotp    #for register()
#         #return 'success otp generated to mail'    #for cmail
        
#         flash(f'OTP has been sent to given mail {useremail}')   #flash code msg
#         #return redirect(url_for('otpverify'))   #for otp.html
#         #return redirect(url_for('otpverify',serverotp=endata(data=gotp)))
#         return redirect(url_for('otpverify',udata=endata(data=userdata)))
#          #encrpting otp data
#     return render_template('register.html')

# #@app.route('/otpverify',methods=['GET','POST'])
# #def otpverify():

# @app.route('/otpverify/<udata>',methods=['GET','POST'])
# def otpverify(udata):
#     #acces the user data
#     if request.method=='POST':
#         user_otp=request.form['otp']
#         #deotp=dedata(data=serverotp)#decryption encrypted otp data
#         de_userdata=dedata(data=udata) #decrypting encrypeted user data
#         #if serverotp==user_otp:
#         #if deotp==user_otp:
#         if de_userdata['otp']==user_otp:
#             cursor=mydb.cursor(buffered=True)
#             cursor.execute('insert into user(username,usermail,password) values(%s,%s,%s)', [de_userdata['username'],de_userdata['useremail'],de_userdata['password']])
#             mydb.commit()
#             flash(f'Successfully registerd pls login')

#             #return 'mysql connected'
#             return "login"
#         else:
#             flash('otp was wrong')
#             #return'otp wrong'
#             return redirect(url_for('otpverify',udata=udata))
#     return render_template('otp.html')

# #login route
# @app.route('/userlogin',methods=['GET','POST'])
# def userlogin():
#     if request.method == 'POST':
#         login_useremail = request.form['useremail']
#         login_password = request.form['password']
#         cursor=mydb.cursor(buffered=True)
#         cursor.execute('select count(*) from user where usermail = %s',[login_useremail])
#         count_usermail = cursor.fetchone()
#         print(count_usermail)
#     return render_template('login.html')
# if __name__ == "__main__":
#     app.run(debug=True,use_reloader=True)