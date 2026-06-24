// Type definitions for Ticket Boy API

export interface User {
  id: number
  email: string
  username: string
  full_name?: string
  role: 'admin' | 'agent' | 'manager' | 'customer'
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Ticket {
  id: number
  title: string
  description?: string
  status: 'open' | 'in_progress' | 'resolved' | 'closed'
  priority: 'low' | 'medium' | 'high' | 'critical'
  creator_id: number
  assignee_id?: number
  created_at: string
  updated_at: string
}

export interface UserCreate {
  email: string
  username: string
  full_name?: string
  password: string
  role?: string
}

export interface TicketCreate {
  title: string
  description?: string
  status?: string
  priority?: string
  assignee_id?: number
}
