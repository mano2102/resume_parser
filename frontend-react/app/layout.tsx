import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
    title: 'HireSense AI',
    description: 'Recruitment intelligence dashboard for resume scoring and matching.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
    return (
        <html lang="en">
            <body>{children}</body>
        </html>
    );
}
