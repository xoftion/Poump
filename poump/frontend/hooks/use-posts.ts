import create from 'zustand';
import api from '@/lib/api';

interface Post {
  id: number;
  platform: string;
  caption: string;
  image_url?: string;
  status: string;
  scheduled_at?: string;
}

interface PostState {
  posts: Post[];
  fetchPosts: () => Promise<void>;
  createPost: (post: Omit<Post, 'id' | 'status'>) => Promise<void>;
}

export const usePosts = create<PostState>((set) => ({
  posts: [],
  fetchPosts: async () => {
    try {
      const response = await api.get('/posts');
      set({ posts: response.data });
    } catch (error) {
      console.error('Failed to fetch posts', error);
    }
  },
  createPost: async (post) => {
    try {
      await api.post('/posts', post);
      // After creating a post, fetch the updated list of posts
      usePosts.getState().fetchPosts();
    } catch (error) {
      console.error('Failed to create post', error);
    }
  },
}));