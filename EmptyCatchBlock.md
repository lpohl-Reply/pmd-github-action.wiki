# Rule: EmptyCatchBlock

### Message:

Avoid empty catch blocks

### Description:

Empty Catch Block finds instances where an exception is caught, but nothing is done.
In most circumstances, this swallows an exception which should either be acted on
or reported.

### Priority:

3 (was 3)

### Example:

```apex
public void doSomething() {
    ...
    try {
        insert accounts;
    } catch (DmlException dmle) {
        // not good
    }
}
```