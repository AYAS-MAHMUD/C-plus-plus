#include<stdio.h>
int main(){
typedef struct Creketer
{
char firstname[20];
char lastname[20];
int age;
int matches;
float average;
}Creketer;

Creketer arr[3];
for(int i=0;i<3;i++){
    scanf("%s",arr[i].firstname);
    scanf("%s",arr[i].lastname);
      scanf("%d",&arr[i].age);
        scanf("%d",&arr[i].matches);
          scanf("%f",&arr[i].average);
}
for(int i=0;i<3;i++){
    printf("name : %s %s\n",arr[i].firstname, arr[i].lastname);
      printf("age : %d\n",arr[i].age);
        printf("matches : %d\n",arr[i].matches);
          printf("average : %f\n",arr[i].average);
}



    return 0;
}