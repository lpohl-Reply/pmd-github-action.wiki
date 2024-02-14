# PMD Rules as applied at Arlanis reply


## Design

Rules that help you discover design issues.

| Rule Name | Message | Priority |
|-|-|-|
|[AvoidDeeplyNestedIfStmts](AvoidDeeplyNestedIfStmts)|Deeply nested if..then statements are hard to read|3 (was 3)|
|[UnusedMethod](UnusedMethod)|Unused methods make understanding code harder|3 (was 3)|
|[CyclomaticComplexity](CyclomaticComplexity)|The {0} ''{1}'' has a{2} cyclomatic complexity of {3}.|5 (was 3)|
|[CognitiveComplexity](CognitiveComplexity)|The {0} ''{1}'' has a{2} cognitive complexity of {3}, current threshold is {4}|5 (was 3)|
|[ExcessiveClassLength](ExcessiveClassLength)|Avoid really long classes.|4 (was 3)|
|[ExcessiveParameterList](ExcessiveParameterList)|Avoid long parameter lists.|5 (was 3)|
|[ExcessivePublicCount](ExcessivePublicCount)|The class {0} has {1} public methods, attributes, and properties (limit: {2})|5 (was 3)|
|[NcssConstructorCount](NcssConstructorCount)|The constructor has an NCSS line count of {0}|3 (was 3)|
|[NcssMethodCount](NcssMethodCount)|The method ''{0}()'' has an NCSS line count of {1} (limit: {2})|3 (was 3)|
|[NcssTypeCount](NcssTypeCount)|The type has an NCSS line count of {0}|3 (was 3)|
|[StdCyclomaticComplexity](StdCyclomaticComplexity)|The {0} ''{1}'' has a Standard Cyclomatic Complexity of {2}.|5 (was 3)|
|[TooManyFields](TooManyFields)|Too many fields|3 (was 3)|


## Best Practices

Rules which enforce generally accepted best practices.

| Rule Name | Message | Priority |
|-|-|-|
|[ApexAssertionsShouldIncludeMessage](ApexAssertionsShouldIncludeMessage)|Apex test assert statement should make use of the message parameter.|5 (was 3)|
|[ApexUnitTestClassShouldHaveAsserts](ApexUnitTestClassShouldHaveAsserts)|Apex unit tests should System.assert() or assertEquals() or assertNotEquals()|3 (was 3)|
|[ApexUnitTestClassShouldHaveRunAs](ApexUnitTestClassShouldHaveRunAs)|Apex unit test classes should have at least one System.runAs() call|3 (was 3)|
|[ApexUnitTestMethodShouldHaveIsTestAnnotation](ApexUnitTestMethodShouldHaveIsTestAnnotation)|Apex test methods should have @isTest annotation.|3 (was 3)|
|[ApexUnitTestShouldNotUseSeeAllDataTrue](ApexUnitTestShouldNotUseSeeAllDataTrue)|Apex unit tests should not use @isTest(seeAllData = true)|3 (was 3)|
|[AvoidGlobalModifier](AvoidGlobalModifier)|Avoid using global modifier|3 (was 3)|
|[AvoidLogicInTrigger](AvoidLogicInTrigger)|Avoid logic in triggers|3 (was 3)|
|[DebugsShouldUseLoggingLevel](DebugsShouldUseLoggingLevel)|Calls to System.debug should specify a logging level.|3 (was 3)|
|[UnusedLocalVariable](UnusedLocalVariable)|Variable ''{0}'' defined but not used|3 (was 5)|


## Documentation

Rules that are related to code documentation.

| Rule Name | Message | Priority |
|-|-|-|
|[ApexDoc](ApexDoc)|ApexDoc comment is missing or incorrect|5 (was 3)|


## Error Prone

Rules to detect constructs that are either broken, extremely confusing or prone to runtime errors.

| Rule Name | Message | Priority |
|-|-|-|
|[ApexCSRF](ApexCSRF)|Avoid making DML operations in Apex class constructor or initializers|1 (was 3)|
|[AvoidDirectAccessTriggerMap](AvoidDirectAccessTriggerMap)|Avoid directly accessing Trigger.old and Trigger.new|3 (was 3)|
|[AvoidHardcodingId](AvoidHardcodingId)|Hardcoding Id's is bound to break when changing environments.|1 (was 3)|
|[AvoidNonExistentAnnotations](AvoidNonExistentAnnotations)|Use of non existent annotations will lead to broken Apex code which will not compile in the future.|3 (was 3)|
|[EmptyCatchBlock](EmptyCatchBlock)|Avoid empty catch blocks|3 (was 3)|
|[EmptyIfStmt](EmptyIfStmt)|Avoid empty 'if' statements|3 (was 3)|
|[EmptyStatementBlock](EmptyStatementBlock)|Avoid empty block statements.|3 (was 3)|
|[EmptyTryOrFinallyBlock](EmptyTryOrFinallyBlock)|Avoid empty try or finally blocks|3 (was 3)|
|[EmptyWhileStmt](EmptyWhileStmt)|Avoid empty 'while' statements|3 (was 3)|
|[InaccessibleAuraEnabledGetter](InaccessibleAuraEnabledGetter)|AuraEnabled getter must be public or global if is referenced in Lightning components|3 (was 3)|
|[MethodWithSameNameAsEnclosingClass](MethodWithSameNameAsEnclosingClass)|Classes should not have non-constructor methods with the same name as the class|3 (was 3)|
|[OverrideBothEqualsAndHashcode](OverrideBothEqualsAndHashcode)|Ensure you override both equals() and hashCode()|3 (was 3)|
|[TestMethodsMustBeInTestClasses](TestMethodsMustBeInTestClasses)|Test methods must be in test classes|3 (was 3)|


## Code Style

Rules which enforce a specific coding style.

| Rule Name | Message | Priority |
|-|-|-|
|[ClassNamingConventions](ClassNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[IfElseStmtsMustUseBraces](IfElseStmtsMustUseBraces)|Avoid using 'if...else' statements without curly braces|1 (was 3)|
|[IfStmtsMustUseBraces](IfStmtsMustUseBraces)|Avoid using if statements without curly braces|1 (was 3)|
|[FieldDeclarationsShouldBeAtStart](FieldDeclarationsShouldBeAtStart)|Field declaration for ''{0}'' should be before method declarations in its class|3 (was 3)|
|[FieldNamingConventions](FieldNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[ForLoopsMustUseBraces](ForLoopsMustUseBraces)|Avoid using 'for' statements without curly braces|1 (was 3)|
|[FormalParameterNamingConventions](FormalParameterNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[LocalVariableNamingConventions](LocalVariableNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[MethodNamingConventions](MethodNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[OneDeclarationPerLine](OneDeclarationPerLine)|Use one statement for each line, it enhances code readability.|3 (was 1)|
|[PropertyNamingConventions](PropertyNamingConventions)|The {0} name ''{1}'' doesn''t match ''{2}''|1 (was 1)|
|[WhileLoopsMustUseBraces](WhileLoopsMustUseBraces)|Avoid using 'while' statements without curly braces|1 (was 3)|


## Performance

Rules that flag suboptimal code.

| Rule Name | Message | Priority |
|-|-|-|
|[AvoidDebugStatements](AvoidDebugStatements)|Avoid debug statements since they impact on performance|1 (was 3)|
|[AvoidDmlStatementsInLoops](AvoidDmlStatementsInLoops)|This rule is deprecated|-|
|[AvoidSoqlInLoops](AvoidSoqlInLoops)|This rule is deprecated|-|
|[AvoidSoslInLoops](AvoidSoslInLoops)|This rule is deprecated|-|
|[EagerlyLoadedDescribeSObjectResult](EagerlyLoadedDescribeSObjectResult)|DescribeSObjectResult could be being loaded eagerly with all child relationships.|4 (was 3)|
|[OperationWithLimitsInLoop](OperationWithLimitsInLoop)|Avoid operations in loops that may hit governor limits|2 (was 3)|


## Security

Rules that flag potential security flaws.

| Rule Name | Message | Priority |
|-|-|-|
|[ApexBadCrypto](ApexBadCrypto)|Apex classes should use random IV/key|1 (was 3)|
|[ApexCRUDViolation](ApexCRUDViolation)|Validate CRUD permission before SOQL/DML operation or enforce user mode|3 (was 3)|
|[ApexCSRF](ApexCSRF)|This rule is deprecated|-|
|[ApexDangerousMethods](ApexDangerousMethods)|Calling potentially dangerous method|2 (was 3)|
|[ApexInsecureEndpoint](ApexInsecureEndpoint)|Apex callouts should use encrypted communication channels|2 (was 3)|
|[ApexOpenRedirect](ApexOpenRedirect)|Apex classes should safely redirect to a known location|3 (was 3)|
|[ApexSharingViolations](ApexSharingViolations)|Apex classes should declare a sharing model if DML or SOQL/SOSL is used|1 (was 3)|
|[ApexSOQLInjection](ApexSOQLInjection)|Avoid untrusted/unescaped variables in DML query|1 (was 3)|
|[ApexSuggestUsingNamedCred](ApexSuggestUsingNamedCred)|Suggest named credentials for authentication|1 (was 3)|
|[ApexXSSFromEscapeFalse](ApexXSSFromEscapeFalse)|Apex classes should escape Strings in error messages|3 (was 3)|
|[ApexXSSFromURLParam](ApexXSSFromURLParam)|Apex classes should escape/sanitize Strings obtained from URL parameters|2 (was 3)|

