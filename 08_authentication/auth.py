users={'admin':'123','user':'abc'}
def login(username,password):
    if username in users and users[username]==password:
        return 'login successful'
    else:
        return 'login failed'