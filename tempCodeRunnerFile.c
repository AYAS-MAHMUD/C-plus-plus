#include<stdio.h>
 
int get_sum (int a,int b){
    int sum=a+b;
    return sum;
}

void say_hi(){
    printf("hi\n");
}


int  main(){
    printf("Main start\n");
    say_hi();
   int result = get_sum(20,30);
   printf("My sum is : %d",result);
return 0;

}

































