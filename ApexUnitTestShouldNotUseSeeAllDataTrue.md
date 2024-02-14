# Rule: ApexUnitTestShouldNotUseSeeAllDataTrue

### Message:

Apex unit tests should not use @isTest(seeAllData = true)

### Description:

Apex unit tests should not use @isTest(seeAllData=true) because it opens up the existing database data for unexpected modification by tests.

### Priority:

3 (was 3)

### Example:

```apex
@isTest(seeAllData = true)
public class Foo {
    public static testMethod void testSomething() {
        Account a = null;
        // This is better than having a NullPointerException
        // System.assertNotEquals(a, null, 'account not found');
        a.toString();
    }
}
```