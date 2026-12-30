print("****Emoji Converter****")

msg = input("Enter your message:")

msg = msg.replace(":)", "😊")
msg = msg.replace(":D","😄")
msg = msg.replace(";)", "😉")
msg = msg.replace(":(","☹️")
msg = msg.replace("B)","😎")
msg = msg.replace(":P","😛")                  
msg = msg.replace(":|","😐")
msg = msg.replace(":O", "😲")
msg = msg.replace("<3","❤️")


print(msg)