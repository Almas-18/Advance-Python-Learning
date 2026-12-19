import auth
print(auth.login('admin','123'))
print(auth.login('user','abc'))
print(auth.login('admin','wrongpassword'))
print(auth.login('sanaam','wrongpassword'))