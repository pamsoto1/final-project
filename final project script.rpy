# The script of the game goes in this file.

image anteater = "images/anteater.png"
image bear = "images/bear.png"
image camel = "images/camel.png"
image dolphin = "images/dolphin.png"
image elephant = "images/elephant.png"
image flamingo = "images/flamingo.png"
image giraffe = "images/giraffe.png"
image horse = "images/horse.png"
image iguana = "images/iguana.png"
image jaguar = "images/jaguar.png"
image koala = "images/koala.png"
image lion = "images/lion.png"
image monkey = "images/monkey.png"
image narwhal = "images/narwal.png"
image owl = "images/owl.png"
image penguin = "images/penguin.png"
image quokka = "images/quokka.png"
image rhino = "images/rhino.png"
image sheep = "images/sheep.png"
image tiger = "images/tiger.png"
image unicorn = "images/unicorn.png"
image vampire = "images/vampire.png"
image oop = "images/oop.png"
image vampirebat = "images/vampirebat.png"
image wolf = "images/wolf.png"
image xylophone = "images/xylophone.png"
image y = "images/y.png"
image zebra = "images/zebra.png"
image welcome = "images/welcome.png"
image customer = "images/customer.png"
image click = "images/click.png"

# The game starts here.

label start:
    play music "audio/theeek.mp3" loop
    jump home

label home:
    show welcome at truecenter
    show screen keyboard_input
    "Welcome to Alphabet Zoo!"
    "Press a letter on the keyboard"
    return

screen keyboard_input:
    key "K_a" action Jump("animal_a")
    key "K_b" action Jump("animal_b")
    key "K_c" action Jump("animal_c")
    key "K_d" action Jump("animal_d")
    key "K_e" action Jump("animal_e")
    key "K_f" action Jump("animal_f")
    key "K_g" action Jump("animal_g")
    key "K_h" action Jump("animal_h")
    key "K_i" action Jump("animal_i")
    key "K_j" action Jump("animal_j")
    key "K_k" action Jump("animal_k")
    key "K_l" action Jump("animal_l")
    key "K_m" action Jump("animal_m")
    key "K_n" action Jump("animal_n")
    key "K_o" action Jump("animal_o")
    key "K_p" action Jump("animal_p")
    key "K_q" action Jump("animal_q")
    key "K_r" action Jump("animal_r")
    key "K_s" action Jump("animal_s")
    key "K_t" action Jump("animal_t")
    key "K_u" action Jump("animal_u")
    key "K_v" action Jump("animal_v")
    key "K_w" action Jump("animal_w")
    key "K_x" action Jump("animal_x")
    key "K_y" action Jump("animal_y")
    key "K_z" action Jump("animal_z")

label animal_a:

    scene anteater at truecenter
    pause 2.0

    "Click to go back"

    jump home

label animal_b:
    scene bear at truecenter
    pause 2.0
   
    "click to go back"
  
    jump home

label animal_c:
    scene camel at truecenter
    pause 2.0
   
    "Click to go back"
   
    jump home

label animal_d:
    scene dolphin at truecenter
    pause 2.0
   
    "click to go back"

    jump home   

label animal_e:
    scene elephant at truecenter
    pause 2.0
  
    "click to go back"
    
    jump home   

label animal_f:
    scene flamingo at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home   

label animal_g:
    scene giraffe at truecenter
    pause 2.0
   
    "click to go back"
     
    jump home   

label animal_h:
    scene horse at truecenter
    pause 2.0
  
    "click to go back"
   
    jump home   

label animal_i:
    scene iguana at truecenter
    pause 2.0
  
    "click to go back"
   
    jump home

label animal_j:
    scene jaguar at truecenter
    pause 2.0
   
    "click to go back"
    
    jump home

label animal_k:
    scene koala at truecenter
    pause 2.0
    
    "click to go back"
   
    jump home

label animal_l:
    scene lion at truecenter
    pause 2.0
    "click to go back"
  
    jump home

label animal_m:
    scene monkey at truecenter
    "monkey isn't working :("

    pause 2.0
   
    "click to go back"
    
    jump home

label animal_n:
    scene narwal at truecenter
    pause 2.0
  
    "click to go back"
   
    jump home   

label animal_o:
    scene owl at truecenter
    pause 2.0
   
    "click to go back"
       
    jump home

label animal_p:
    scene penguin at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_q:
    scene quokka at truecenter
    pause 2.0
   
    "click to go back"
   
    jump home

label animal_r:
    scene rhino at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_s:
    scene sheep at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_t:
    scene tiger at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_u:
    scene unicorn at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_v:
    scene vampire at truecenter
    pause 1.0
    jump oop

label oop:
    scene oop at truecenter
    pause 1.0
    jump vampirebat

label vampirebat:
    scene vampirebat at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_w:
    scene wolf at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_x:
    scene xylophone at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_y:
    scene y at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home

label animal_z:
    scene zebra at truecenter
    pause 2.0
    
    "click to go back"
    
    jump home