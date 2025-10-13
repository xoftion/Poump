import create from 'zustand';
import axios from 'axios';

interface User {
  name: string;
  email: string;
  avatar: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  login: (token: string) => void;
  logout: () => void;
  setUser: (user: User) => void;
}

export const useAuth = create<AuthState>((set) => ({
  user: null,
  token: null,
  login: (token) => {
    set({ token });
    axios.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  },
  logout: () => {
    set({ user: null, token: null });
    delete axios.defaults.headers.common['Authorization'];
  },
  setUser: (user) => set({ user }),
}));