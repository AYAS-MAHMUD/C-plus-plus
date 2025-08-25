#include<stdio.h>
int main(){
FILE *p;
p=fopen("AAAAAAAAAAAAAAA.exe","w");



for(int i=65;i<=90;i++){
   fputc(i,p);
}

fprintf(p,"what's up...");



fclose(p);
   return 0;
}