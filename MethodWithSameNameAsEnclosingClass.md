# Rule: MethodWithSameNameAsEnclosingClass

### Message:

Classes should not have non-constructor methods with the same name as the class

### Description:

Non-constructor methods should not have the same name as the enclosing class.

### Priority:

3 (was 3)

### Example:

```apex
public class MyClass {
    // this is OK because it is a constructor
    public MyClass() {}
    // this is bad because it is a method
    public void MyClass() {}
}
```