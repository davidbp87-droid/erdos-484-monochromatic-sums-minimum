/* Exact m_2(N) for Erdos #484 (2 colours) by branch and bound.
   Variables: colours of 1..N-1 (vertex N cannot be in a pair a<b, a+b<=N).
   DFS in vertex order 1,2,...; c_1=0 by colour-swap symmetry.
   forced = #{s in [3,N]: some already-assigned same-colour pair sums to s}
   is a lower bound on the final count (assigning more vertices can only
   create monochromatic pairs), so branches with forced>=best are pruned.
   Initial best = parity colouring improved by single-flip local search.
   Exhaustion (aborted=0) therefore proves optimality. Solver-trusted:
   this program is the proof; adversarial.py brute-forces N<=22. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static int N,V; // variables 1..N-1
static int col[256],order[256],mono[512],poss[512];
static int best,bestcol[256],forced;
static long long nodes,limit; static int aborted;
static int count_coloring(int*c){int cnt=0;for(int s=3;s<=N;s++){int f=0;for(int a=1;a<s;a++){int b=s-a;if(b<=N-1&&a<b&&c[a]==c[b])f=1;}cnt+=f;}return cnt;}
static void dfs(int idx){
 if(aborted) return;
 if(++nodes>limit){aborted=1;return;}
 if(forced>=best) return;
 if(idx==V){
   if(forced<best){best=forced;memcpy(bestcol,col,sizeof col);printf("new best %d nodes %lld\n",best,nodes);fflush(stdout);}
   return;
 }
 int v=order[idx];
 for(int c=0;c<2;c++){
   if(idx==0&&c==1) continue;
   col[v]=c; int dforced=0;
   // apply
   for(int a=1;a<=V;a++){ if(a==v) continue; int s=v+a; if(s>N) continue;
     if(col[a]>=0){ poss[s]--; if(col[a]==c){ if(mono[s]==0)dforced++; mono[s]++; } }
   }
   forced+=dforced;
   dfs(idx+1);
   forced-=dforced;
   for(int a=1;a<=V;a++){ if(a==v) continue; int s=v+a; if(s>N) continue;
     if(col[a]>=0){ poss[s]++; if(col[a]==c) mono[s]--; }
   }
   col[v]=-1;
   if(aborted) return;
 }
}
int main(int argc,char**argv){
 N=atoi(argv[1]); limit=atoll(argv[2]); V=N-1;
 for(int i=1;i<=V;i++)col[i]=-1;
 for(int s=3;s<=N;s++){int p=0;for(int a=1;a<s;a++)if(a<s-a)p++;poss[s]=p;}
 // order: middle first by pair participation
 int idx=0; int used[256]={0};
 for(int t=0;t<V;t++){int bv=-1,bp=-1;for(int v=1;v<=V;v++)if(!used[v]){int p=0;for(int a=1;a<=V;a++)if(a!=v&&v+a<=N)p++;if(p>bp){bp=p;bv=v;}}used[bv]=1;order[idx++]=bv;}
 // initial best: parity + local search flips
 int c[256]; for(int i=1;i<=V;i++)c[i]=i&1;
 best=count_coloring(c); memcpy(bestcol,c,sizeof c);
 int improved=1;
 while(improved){improved=0;for(int v=1;v<=V;v++){c[v]^=1;int val=count_coloring(c);if(val<best){best=val;memcpy(bestcol,c,sizeof c);improved=1;}else c[v]^=1;}}
 printf("N=%d initial best %d order:",N,best);for(int i=0;i<V;i++)printf(" %d",order[i]);printf("\n");fflush(stdout);
 struct timespec a,b;clock_gettime(CLOCK_MONOTONIC,&a);
 dfs(0);
 clock_gettime(CLOCK_MONOTONIC,&b);
 double t=(b.tv_sec-a.tv_sec)+1e-9*(b.tv_nsec-a.tv_nsec);
 printf("N=%d best=%d aborted=%d nodes=%lld time=%.3f witness=",N,best,aborted,nodes,t);
 for(int i=1;i<=V;i++)printf("%d",bestcol[i]);
 printf(" recount=%d\n",count_coloring(bestcol));
 return 0;
}
