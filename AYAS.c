#include<stdio.h>
float add(float a, float b){
 return a+b;
}
float subtract(float a, float b){
 return a-b;
}
float multiply(float a, float b){
 return a*b;
}
float devide(float a, float b){
 return a/b;
}

int  main(){
    
    float a,b;
    printf("enter the value a and b : ");   //Input 2 number.........
    scanf("%f%f",&a,&b);
float add_result;
  float subtract_result;
    float multiply_result;
     float devide_result;
    
    add_result= add(a,b);
    subtract_result= subtract(a,b);
    multiply_result= multiply(a,b);
    devide_result= devide(a,b);


    printf("add : %f, subtract : %f, multifly : %f, devide : %f\n",add_result,subtract_result,multiply_result,devide_result);
    
return 0;

}
































