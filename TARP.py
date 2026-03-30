#include <RCSwitch.h>

RCSwitch mySwitch = RCSwitch();


#define trig_Pin 10
#define echo_Pin 11
int mode =0;
 int motor_en=3;
 int but1=A0;  
 int but2=A1;  
 int but3=5;  
 int but4=6;  
 int but5=7;  
 int but6=8;  
 int but3_state=0;
 int but4_state=0;
 int but5_state=0;
 int but6_state=0;
 int led = 9;  
 int x=60;  
 int y=0; 
 int z=0; 
 int a=0;
 int c;  
 int obc_sw=A2;
 int obc_state;
 int distance; 
 int ultrasonic_stop=0; 
 //#include <LiquidCrystal.h>
//LiquidCrystal lcd(A0, A1, A2, A3, A4, A5);//RS,EN,D4,D5,D6,D7
 #include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27,16,2); 
 void setup(){  
  lcd.init();lcd.backlight();
  Serial.begin(9600); 
  pinMode(13,OUTPUT); 
  pinMode(9,OUTPUT);
  pinMode(10,OUTPUT);    
  pinMode(11,INPUT); 
   pinMode(A2,INPUT_PULLUP);
  pinMode(A0,INPUT_PULLUP);  
  pinMode(A1,INPUT_PULLUP);  
  pinMode(A3,INPUT);  
  pinMode(6,INPUT);  
  pinMode(7,INPUT);  
  pinMode(8,INPUT);  
  //lcd.begin(16,2);  
  lcd.setCursor(0,0);
  lcd.print("    WELCOME    ");
  lcd.setCursor(0,1);
  lcd.print("HAVE A GOOD DAY");
 // Serial.println("welcome");
  delay(2000); // Waiting for a while
  lcd.clear();
  delay(100);
  digitalWrite(13, LOW);
  mySwitch.enableReceive(0);// Receiver on interrupt 0 => that is pin #2
  
 }  


 void loop(){  
  int god=x;

  if(x<=60){digitalWrite(13, LOW);analogWrite(3,0);analogWrite(5,0);}
  else if(x>60 && x <= 100){digitalWrite(13, HIGH);
  analogWrite(3,100);analogWrite(5,80);}
  else if(x > 100 ){analogWrite(3,(x/2 +40));analogWrite(5,(x/2 +40));}
  lcd_1();  
  obstacle();
  //attachInterrupt(digitalPinToInterrupt(but1),increase,LOW);  
  //attachInterrupt(digitalPinToInterrupt(but2),decrease,LOW);  
  if(digitalRead(but1)==LOW){increase(); delay(100); }
  if(digitalRead(but2)==LOW){decrease(); delay(100); }
 
  c=0;
  //capture_speed();
  Bluetoothcontrol();
  keypad_control();
  
 }  
 void increase()  
 {  
  delay(50);
  if(x>50 && x<260 && c==0){  
   c=1;  
   x=x+20; 
   y=((x-60)/2);
     Serial.println(x);
    if(x == 80){analogWrite(9,90);}
    else if(x > 250){analogWrite(9,253);}
    else if(x != 80){analogWrite(9,x);}
   return x;  
  }  
  else if(x >260){  
   x=260;  
  }  
 }  
 void decrease(){  
  delay(50);
  if(x>60 && x<=260 && c==0){  
   c=1;  
   x=x-20;  
   if(x<60){analogWrite(3,0);}
   return x;  
  }  
  else if(x<60){  
   x=60;  
  }  
 }

 void lcd_1()

 {
   y=((x-60)/2);if(y<0){y=0;}
   lcd.setCursor(0,1);
   if(y!=100){lcd.print("speed: ");lcd.print(y);}
   else if(y==100){lcd.print("speed:");lcd.print(y);}
  
 }
 void capture_speed()
 {
  
   but3_state=digitalRead(A3);
   but4_state=digitalRead(6);
   but5_state=digitalRead(7);
   but6_state=digitalRead(8);
  if(but3_state== HIGH){z=100;lcd2();if(x>z){(x=x-5);analogWrite(3,x);}}
  else if(but4_state==HIGH){z=140;lcd2();if(x>z){(x=x-5);analogWrite(3,x);}}
  else if(but5_state==HIGH){z=180;lcd2();if(x>z){(x=x-5);analogWrite(3,x);}}
  else if(but6_state==HIGH){z=220;lcd2();if(x>z){(x=x-5);analogWrite(3,x);}}
  else if(but3_state==LOW && but4_state==LOW && but5_state==LOW && but6_state==LOW)
  { lcd.setCursor(0,0);lcd.print("No cruize Set:");}
 }
 void lcd2()
{
   lcd.setCursor(0,0);
  lcd.print("cruize limit:");
  a=(z-60)/2;
  lcd.print(a);
}

void obstacle()
{ obc_state=digitalRead(A2);
  if(obc_state == HIGH){
   read_dist();delay(10);
  if (distance <= 10 && x > 140){x=140;delay(10);analogWrite(9,x);ultrasonic_stop=4;x=0;}  
  read_dist();delay(10);
  if(distance <= 7 && x > 120){x=120;delay(10);analogWrite(9,x);ultrasonic_stop=3;x=0;}
  read_dist();delay(10);
  if(distance <= 5 && x > 100){x=100;delay(10);analogWrite(9,x);ultrasonic_stop=2;x=0;}
  read_dist();delay(10);
  if(distance <= 3){x=60;delay(200);analogWrite(9,x);ultrasonic_stop=1;x=0;}
  read_dist();delay(10);
  if(ultrasonic_stop==1 && distance > 3 ){x=z;delay(10);analogWrite(9,x);ultrasonic_stop=0;x=0;}
  delay(10);
  if(ultrasonic_stop==2 && distance > 5 ){x=z;delay(10);analogWrite(9,x);ultrasonic_stop=0;x=0;}
  delay(10);
  if(ultrasonic_stop==3 && distance > 7 ){x=z;delay(10);analogWrite(9,x);ultrasonic_stop=0;x=0;}
  delay(10);
  if(ultrasonic_stop==4 && distance > 10 ){x=z;delay(10);analogWrite(9,x);ultrasonic_stop=0;x=0;}
  //lcd.setCursor(11,1);lcd.print("D:");lcd.print(distance);
  if(distance<10){lcd.setCursor(11,1);lcd.print("D:  ");lcd.print(distance);} 
  if(distance>9){lcd.setCursor(11,1);lcd.print("D: ");lcd.print(distance);}
  if(distance>99){lcd.setCursor(11,1);lcd.print("D:");lcd.print(distance);}
  }
 
}
void read_dist()
{
  digitalWrite(trig_Pin, LOW);
  delayMicroseconds(2);
  digitalWrite(trig_Pin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trig_Pin, LOW);
  long duration = pulseIn(echo_Pin, HIGH);
  distance = duration / 58;
}

 void Bluetoothcontrol() {
   int value = Serial.read();
  if (Serial.available() > 0) {
    Serial.println(value);}
 if (value == 'A'|| mode ==1) {mode=1;
    z=100;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}}
 if (value == 'B'|| mode ==2){mode=2;
    z=140;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}}
 if (value == 'C'|| mode == 3) {mode=3;
    z=180;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}}
 if (value == 'D' ||mode == 4){mode=4;
    z=220;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}}
 if (value == 'N' ||mode == 5){ mode = 5;lcd.setCursor(0,0);lcd.print("No cruize Set:");}
 if(mode==0){ lcd.setCursor(0,0);lcd.print("No cruize Set:");}
}
 
void keypad_control() {
   int value = mySwitch.getReceivedValue();
  if (mySwitch.available() && value == 5|| value == 6 ||value == 7 || value == 8 || value == 10 ) {
    
   // Serial.println(value);}
 if (value == 5|| mode ==1) {mode=1;
    z=100;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}/*Serial.println("cruize Set:20");*/}
 if (value == 6|| mode ==2){mode=2;
    z=140;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}/*Serial.println("cruize Set:40");*/}
 if (value == 7|| mode == 3) {mode=3;
    z=180;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}/*Serial.println("cruize Set:60");*/}
 if (value == 8 ||mode == 4){mode=4;
    z=220;lcd2();if(x>z){(x=x-5);analogWrite(9,x);}/*Serial.println("cruize Set:80");*/}
 if (value == 10 ||mode == 5){ mode = 5;lcd.setCursor(0,0);lcd.print("No cruize Set:");/*Serial.println("No cruize Set:");*/}
}
}
  void motor_speed_en()
{
//if(y==10){analogWrite(3,135);}
}