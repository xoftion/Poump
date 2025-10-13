"use client";

import { usePathname } from 'next/navigation';
import { UserNav } from '@/components/core/user-nav';
import { ThemeToggle } from '@/components/core/theme-toggle';

export function Header() {
  const pathname = usePathname();
  const title = pathname.split('/').pop();
  const formattedTitle = title ? title.charAt(0).toUpperCase() + title.slice(1) : 'Dashboard';

  return (
    <header className="flex items-center justify-between p-4 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
      <h1 className="text-2xl font-semibold text-gray-800 dark:text-white">{formattedTitle}</h1>
      <div className="flex items-center space-x-4">
        <ThemeToggle />
        <UserNav />
      </div>
    </header>
  );
}