# Rule: NcssMethodCount

### Message:

The method ''{0}()'' has an NCSS line count of {1} (limit: {2})

### Description:

This rule uses the NCSS (Non-Commenting Source Statements) algorithm to determine the number of lines
of code for a given method. NCSS ignores comments, and counts actual statements. Using this algorithm,
lines of code that are split are counted as one.

### Priority:

3 (was 3)

### Example:

```apex
public class Foo extends Bar {
    //this method only has 1 NCSS lines
    public Integer method() {
        super.method();



        return 1;
    }
}
```