# Rule: NcssConstructorCount

### Message:

The constructor has an NCSS line count of {0}

### Description:

This rule uses the NCSS (Non-Commenting Source Statements) algorithm to determine the number of lines
of code for a given constructor. NCSS ignores comments, and counts actual statements. Using this algorithm,
lines of code that are split are counted as one.

### Priority:

3 (was 3)

### Example:

```apex
public class Foo extends Bar {
    //this constructor only has 1 NCSS lines
    public Foo() {
        super();




        super.foo();
}
}
```