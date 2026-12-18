<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-charter-capital-reduction.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-charter-capital-reduction'
)

$ErrorActionPreference = 'Stop'
$SkillId = '008'
$SkillSlug = 'ent-charter-capital-reduction'
$RepoUrl = 'https://github.com/vbc-official/ent-charter-capital-reduction.git'

$RequiredInputs = @(
    @{ Field = 'Lý do giảm vốn'; Detail = 'Giảm do hoàn trả vốn sau 2 năm hoạt động, do không góp đủ trong 90 ngày, hay do mua lại phần vốn góp/cổ phần.' },
    @{ Field = 'Báo cáo tài chính gần nhất'; Detail = 'Bảng cân đối kế toán và danh sách các khoản nợ, nghĩa vụ tài sản hiện có của công ty.' },
    @{ Field = 'Mức vốn trước và sau khi giảm'; Detail = 'Vốn điều lệ hiện tại, số vốn dự kiến giảm, mức vốn còn lại và tỷ lệ sở hữu sau khi giảm.' },
    @{ Field = 'Thông tin chủ nợ và cam kết'; Detail = 'Danh sách chủ nợ (nếu có) và phương án thanh toán đủ các khoản nợ và nghĩa vụ tài sản.' }
)
$Checklist = @(
    'Nghị quyết/Quyết định và Biên bản họp về việc giảm vốn điều lệ.',
    'Báo cáo tài chính gần nhất kèm bản cam kết bảo đảm thanh toán đủ nợ.',
    'Thông báo thay đổi nội dung đăng ký doanh nghiệp và danh sách thành viên mới.',
    'Checklist kiểm tra điều kiện 2 năm và đối chiếu vốn pháp định ngành nghề.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục giảm vốn điều lệ hợp pháp và thông báo chủ nợ'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
