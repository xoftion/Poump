"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Home, Calendar, BarChart2, MessageSquare, Settings } from 'lucide-react';
import { cn } from '@/lib/utils';

const navItems = [
  { href: '/dashboard', icon: Home, label: 'Dashboard' },
  { href: '/dashboard/composer', icon: MessageSquare, label: 'Composer' },
  { href: '/dashboard/calendar', icon: Calendar, label: 'Calendar' },
  { href: '/dashboard/analytics', icon: BarChart2, label: 'Analytics' },
  { href: '/dashboard/settings', icon: Settings, label: 'Settings' },
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 flex-shrink-0 p-4 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700">
      <div className="flex items-center justify-center h-16">
        <h1 className="text-2xl font-bold text-gray-800 dark:text-white">Poump</h1>
      </div>
      <nav className="mt-8">
        <ul>
          {navItems.map((item) => (
            <li key={item.href}>
              <Link href={item.href} className={cn(
                  "flex items-center px-4 py-2 text-gray-600 dark:text-gray-300 rounded-md hover:bg-gray-200 dark:hover:bg-gray-700",
                  pathname === item.href && "bg-gray-200 dark:bg-gray-700"
              )}>
                <item.icon className="w-6 h-6 mr-2" />
                {item.label}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </aside>
  );
}