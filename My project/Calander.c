#include<stdio.h>
int getFirstDayoftheyear(int year){
        int day=(year*365 + ((year-1)/4)-((year-1) / 100) + ((year-1) / 400)) % 7;
        return day;
    }
int main(){
    
char *months[]={"January","Fabruary","March","April","May","June","July","August","September","October","November","December"};/*First of all Declare the months*/
int dayinmonth[]={31,28,31,30,31,30,31,31,30,31,30,31};
int i,j,totaldays,weakday=0,spaceCounter=0,year;
printf("Enter your favorite year : "); 
scanf("%d",&year);   /*Input year*/
printf("\n************* Welcome to %d *************\n",year);  //The Title... 
if(year%4==0 && year%100!=0){ /*If be leap year then Favruary = 29*/
    dayinmonth[1]=29;
}
weakday=getFirstDayoftheyear(year); /*Function Call*/
for(i=0;i<12;i++){
    printf("\n\n\n...................%s.....................\n",months[i]);/* 2 number step*/
    printf("\n   Sun   Mon   Tue   Wed   Thu   Fri   Sat\n\n");/* 3 number step*/
    for(spaceCounter=1;spaceCounter<=weakday;spaceCounter++){
        printf("      ");
    }

totaldays=dayinmonth[i];


    for( j=1;j<=totaldays;j++){
        printf("%6d",j);
        weakday++;
        if(weakday>6){
            weakday=0;
            printf("\n");
        }
    }
}
    return 0;
}