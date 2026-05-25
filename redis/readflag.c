 #include <stdio.h>
 #include <stdlib.h>
 
 int main(void) {
     const char *path = "/flag";
     FILE *f = fopen(path, "rb");
     if (!f) {
         perror("fopen");
         return 1;
     }
 
     const size_t BUF_SIZE = 64 * 1024;
     char *buf = malloc(BUF_SIZE);
     if (!buf) {
         perror("malloc");
         fclose(f);
         return 1;
     }
 
     size_t n = fread(buf, 1, BUF_SIZE, f);
     if (ferror(f)) {
         perror("fread");
         free(buf);
         fclose(f);
         return 1;
     }
 
     if (n > 0) {
         size_t written = fwrite(buf, 1, n, stdout);
         (void)written;
     }
 
     free(buf);
     fclose(f);
     return 0;
 }
 