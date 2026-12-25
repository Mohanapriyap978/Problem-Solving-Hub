class Solution {
    public int arrangeCoins(int n) {
      int count=0;
      while(n>count){
        count+=1;
        n=n-count;
      }
      return count;
    }
}
