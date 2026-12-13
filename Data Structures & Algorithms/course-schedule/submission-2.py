class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # EDGE1: IMPOSSIBLE IF NO COURSES HAVENO PREREQES
        # 2) if any do, work backawrds?

        # O(N)
        courses = {}
        prereqs = {}
        for course, req in prerequisites:
            courses.setdefault(course, set()).add(req)
            prereqs.setdefault(req, []).append(course)

        # counter to check for empty courses
        remaining = numCourses

        # O(N)
        complete = []
        for course in range(numCourses):
            if course not in courses:
                complete.append(course)
                remaining -= 1
        
        # loop while there are new courses available and not all done:
        # outer loop is O(N) so total would be O(N*SUMMATON(N))?
        while complete:
            course = complete.pop()
            if course not in prereqs:
                continue

            # O(N) (but like acatully summation n?)
            for parent in prereqs[course]:
                courses[parent].remove(course)
                if not courses[parent]:
                    remaining -= 1
                    complete.append(parent)


        if remaining:
            return False
        return True


        