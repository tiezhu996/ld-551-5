import type { Course } from '@/types/course'
import type { User } from '@/types/user'

export interface Certificate {
  id: number
  user_id: number
  course_id: number
  certificate_no: string
  issued_at: string
  user?: User
  course?: Course
}
