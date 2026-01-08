queries = {
    1: """
        SELECT c.firstName, c.lastName, COUNT(cg.guardianId) AS guardian_count
        FROM sdn_uat.child c
        JOIN sdn_uat.child_guardian cg ON c.id = cg.childId AND cg.status = 1
        GROUP BY c.id
        HAVING COUNT(cg.guardianId) > 2;
    """,
    2:"""
    SELECT childId, item
FROM sdn_uat.childAdditionalItem;
WHERE status=1 AND isDeleted=0;""",
3:"""
SELECT COUNT(c.id)
FROM sdn_uat.child c
JOIN sdn_uat.childAttendance a ON c.id = a.childId
LEFT JOIN sdn_uat.childBookingDetail b 
    ON c.id = b.childId 
    AND a.createdDate = b.joiningDate  -- Fix column name if needed
WHERE b.id IS NULL 
    AND a.attendance = 'present'
    AND c.status = 1
    AND c.isDeleted = 0;

""",
4:"""
SELECT 
c.id,
    c.firstName, 
    c.lastName, 
    b.joiningDate, 
    COUNT(*) AS duplicate_count
FROM sdn_uat.child c
JOIN sdn_uat.childBookingDetail b 
    ON c.id = b.childId
WHERE 
    b.status = 1 
    AND b.isDeleted = 0
GROUP BY 
    c.id, 
    b.joiningDate
HAVING COUNT(*) > 1;
""",
5:"""
SELECT 
    c.firstName, 
    c.lastName, 
    DATE_FORMAT(FROM_UNIXTIME(a.timeOut), '%m-%d-%Y %r') AS timeOut,
    DATE_FORMAT(FROM_UNIXTIME(b.closingTime), '%m-%d-%Y %r') AS closingTime
FROM sdn_uat.child c
JOIN sdn_uat.childAttendance a ON c.id = a.childId
JOIN sdn_uat.branch b ON c.branchId = b.id
WHERE c.status=1 AND c.isDeleted=0 AND a.timeOut > b.closingTime;
""",
6:"""
SELECT c.id,c.firstName,c.lastName,a.type
FROM sdn_uat.child c
JOIN sdn_uat.childFinanceDetail a ON c.id = a.childId
WHERE  a.type=’funded’ a.status = 1 AND a.isDeleted=0;
""",
7:"""
SELECT COUNT(*) AS funded_children
FROM sdn_uat.child c
JOIN sdn_uat.childFinanceDetail a ON c.id = a.childId
WHERE a.status=1 AND a.isDeleted=0 AND a.type = 'funded'
""",
8:"""
SELECT 
    c.id AS childId,
    CONCAT(c.firstName, ' ', c.lastName) AS childName,
    f.fundedFinanceHoursPerWeek AS weeklyFundingHours,
    f.startDate,
    f.endDate
FROM sdn_uat.child c
JOIN childFinanceDetail f ON f.childId = c.id
WHERE f.status=1 AND f.isDeleted=0 AND f.fundedFinanceHoursPerWeek > 0;
""",
9:"""
""",
}