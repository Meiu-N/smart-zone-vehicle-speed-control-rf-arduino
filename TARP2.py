#include <Keypad.h>
#include <RCSwitch.h>
RCSwitch mySwitch = RCSwitch();
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27,16,2);  // set the LCD address to 0x27 for a 16 chars and 2 line display


const byte numRows= 4;          //number of rows on the keypad

const byte numCols= 4;          //number of columns on the keypad


char keymap[numRows][numCols]= 

{

{'1', '2', '3', 'A'}, 

{'4', '5', '6', 'B'}, 

{'7', '8', '9', 'C'},

{'*', '0', '#', 'D'}

};

int love=0;
int love1=0;
char keypressed;                 

char code[]= {'1','2','3','4'};  //The default password

int mode =0;
byte rowPins[numRows] =  {11,10,9,8};//Rows 0 to 3 

byte colPins[numCols]= {7,6,5,4}; //Columns 0 to 3



Keypad myKeypad= Keypad(makeKeymap(keymap), rowPins, colPins, numRows, numCols);


void setup()

         {
          
          pinMode(12, INPUT_PULLUP);
          Serial.begin(9600);

          lcd.init();                      // initialize the lcd 

          lcd.backlight();

          lcd.setCursor(4,0);

          lcd.print("WELOCME");           
             }                                 




void loop()

{
  keypressed = myKeypad.getKey(); 
  if(mode == 0){
  lcd.setCursor(0,0);lcd.print(" Speed controler");
  lcd.setCursor(0,1);lcd.print("pres * vh1 # vh2");}
  if(keypressed == '*'||keypressed == '#' ){lcd.setCursor(0,1);lcd.print("                ");}
  if(digitalRead(12)==LOW){mode=0;}
 while(keypressed == '*'|| mode == 1){
 mode = 1;
 lcd.setCursor(0,0);
 lcd.print("ENTER VEHICLE NO");
 main_lp1();
 if(digitalRead(12)==LOW){mode=0;}
 }
 
 while(keypressed== '#' || mode == 2){mode = 2;
 lcd.setCursor(0,0);
 lcd.print("ENTER VEHICLE NO");
 main_lp2();
 if(digitalRead(12)==LOW){mode=0;}
 }
 
 set_vehicle_1_limit();
 set_vehicle_2_limit();
 
 }
 

void main_lp1()
{
  keypressed = myKeypad.getKey();               //4x4 key to be pressed
   
 if(keypressed == '5' && mode == 1){  
   lcd.setCursor(4,1);
   lcd.print("5"); delay(400);love = 1;}     
  if (keypressed == '0' && love == 1){
   lcd.setCursor(5,1);
   lcd.print("0"); delay(400);love = 2;}
  if (keypressed == '4'&& love == 2){
   lcd.setCursor(6,1);
   lcd.print("4");love = 3;keypressed = '20'; delay(400);}
  if (keypressed == '4'&& love == 3){
   lcd.setCursor(7,1);
   lcd.print("4");
   mode=3; love =4;
   lcd.setCursor(0,0);
   lcd.print("VH1>>TN23 BH5044");
   lcd.setCursor(0,1);
   lcd.print("enter limit");}
   if (!mode == 3) {wrong_no();mode = 0;}
                  }

void set_vehicle_1_limit()
{ 
 while(keypressed == 'A'&& mode == 3){
  lcd.setCursor(12,1);
  lcd.print("20");keypressed = 'z';mySwitch.send("0101");}
 while(keypressed == 'B'&& mode == 3){
  lcd.setCursor(12,1);
  lcd.print("40");keypressed = 'z';mySwitch.send("0110");}
  while(keypressed == 'C'&& mode == 3){
  lcd.setCursor(12,1);
  lcd.print("60");keypressed = 'z';mySwitch.send("0111");}
  while(keypressed == 'D'&& mode == 3){
  lcd.setCursor(12,1);
  lcd.print("80");keypressed = 'z';mySwitch.send("1000");} 
}

void main_lp2()
{
  keypressed = myKeypad.getKey();               //4x4 key to be pressed
 if(keypressed == '9' && mode == 2){  
   lcd.setCursor(4,1);
   lcd.print("9"); delay(400);love1 = 1;}     
  if (keypressed == '1' && love1 == 1){
   lcd.setCursor(5,1);
   lcd.print("1"); delay(400);love1 = 2;}
  if (keypressed == '8'&& love1 == 2){
   lcd.setCursor(6,1);
   lcd.print("8");love1 = 3;keypressed = '20'; delay(400);}
  if (keypressed == '7'&& love1 == 3){
   lcd.setCursor(7,1);
   lcd.print("7");
   mode=4; love1 =4;
   lcd.setCursor(0,0);
   lcd.print("VH2>>TN39 AP9187");
   lcd.setCursor(0,1);
   lcd.print("enter limit");}
   if (!mode == 4) {wrong_no();mode = 0;}
                  }

void set_vehicle_2_limit()
{ 
 while(keypressed == 'A'&& mode == 4){
  mySwitch.send("0001");
  lcd.setCursor(12,1);
  lcd.print("20");keypressed = 'z';mySwitch.send("0001");}
 while(keypressed == 'B'&& mode == 4){
  lcd.setCursor(12,1);
  lcd.print("40");keypressed = 'z';mySwitch.send("0010");}
  while(keypressed == 'C'&& mode == 4){
  lcd.setCursor(12,1);
  lcd.print("60");keypressed = 'z';mySwitch.send("0011");}
  while(keypressed == 'D'&& mode == 4){
  lcd.setCursor(12,1);
  lcd.print("80");keypressed = 'z';mySwitch.send("0100");} 
}






int wrong_no()
{
lcd.clear();
lcd.setCursor(0,0);
lcd.print("wrong entry");
lcd.setCursor(0,1);
lcd.print("please try again");
delay(2000);
}