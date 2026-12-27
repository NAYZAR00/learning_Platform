import { EmptyState, PageHeader } from "../academy/kit.jsx";
import { PageTabs } from "../academy/Shell.jsx";
import { Link } from "../router.jsx";
import Announcements from "./Announcements";
import Log from "./Log";
import Overview from "./Overview";
import type { Role } from "./parts";
import { SubmissionList, SubmissionPage } from "./Submissions";
import Users from "./Users";
import ContentEditor from "./content/ContentEditor";
import ContentList from "./content/ContentList";
import { kindOf } from "./content/schema";
import "./admin.css";

const STAFF: [string, string][] = [["/admin", "Overview"], ["/admin/submissions", "Submissions"], ["/admin/content", "Content"]];
const ADMIN: [string, string][] = [["/admin/users", "Accounts"], ["/admin/announcements", "Announcements"], ["/admin/log", "Changes"]];

// For instructors and admins. The server checks the role again on every
// request; hiding a page here is only for tidiness.
export default function AdminPage({ path, account }: { path: string; account: { username: string; role: Role } | null }) {
  const role = account?.role || "student";
  const tabs = role === "admin" ? [...STAFF, ...ADMIN] : role === "instructor" ? STAFF : [];
  if (tabs.length === 0) {
    return <div className="card"><EmptyState as="h1" mood="sleepy" title="This page is for instructors and admins" action={<Link to={account ? "/" : "/account"} className="btn btn-primary">{account ? "Go to the home page" : "Sign in"}</Link>}>Sign in with an account that has one of these roles.</EmptyState></div>;
  }
  const one = /^\/admin\/submissions\/(\d+)$/.exec(path)?.[1];
  if (one) return <SubmissionPage key={one} id={one} />;
  const [, , , k, item] = path.split("/").map(decodeURIComponent), kind = path.startsWith("/admin/content") ? kindOf(k || "challenge") : undefined;
  if (kind && item && !(item === "new" && !kind.create)) return <ContentEditor key={path} kind={kind} id={item} account={account!} />;
  const tab = kind && !item ? "content" : tabs.find(([to]) => to === path);
  if (!tab) return <div className="card"><EmptyState as="h1" mood="wow" title="There's no page here" action={<Link to="/admin" className="btn btn-primary">Go to the overview</Link>}>It may need another role.</EmptyState></div>;
  return (
    <>
      <PageHeader title="Admin" />
      <PageTabs items={tabs} path={kind ? "/admin/content" : path} label="Admin pages" />
      {kind ? <ContentList key={kind.id} kind={kind} /> : path === "/admin" ? <Overview /> : path === "/admin/submissions" ? <SubmissionList /> : path === "/admin/users" ? <Users me={account!.username} /> : path === "/admin/announcements" ? <Announcements /> : <Log />}
    </>
  );
}
